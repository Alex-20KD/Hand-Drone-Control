"""
gesture_recognizer.py

Traduce una lista de landmarks de mano en un gesto/comando de alto nivel.

Los índices de landmarks siguen la convención de MediaPipe Hands:
https://developers.google.com/mediapipe/solutions/vision/hand_landmarker
"""

import math
from enum import Enum


class Gesture(Enum):
    NONE = "none"
    OPEN_PALM = "open_palm"       # despegar
    CLOSED_FIST = "closed_fist"   # aterrizar
    POINT_UP = "point_up"         # subir
    POINT_DOWN = "point_down"     # bajar


# IDs de landmarks clave (MediaPipe)
THUMB_TIP = 4
INDEX_TIP = 8
MIDDLE_TIP = 12
RING_TIP = 16
PINKY_TIP = 20
WRIST = 0

# IDs de articulaciones MCP (base de cada dedo)
THUMB_MCP = 2
INDEX_MCP = 5
MIDDLE_MCP = 9
RING_MCP = 13
PINKY_MCP = 17

# Pares (punta, base) para cada dedo
FINGER_TIPS = [THUMB_TIP, INDEX_TIP, MIDDLE_TIP, RING_TIP, PINKY_TIP]
FINGER_MCPS = [THUMB_MCP, INDEX_MCP, MIDDLE_MCP, RING_MCP, PINKY_MCP]

# Umbral: si dist(tip, wrist) > dist(mcp, wrist) * FACTOR, el dedo está extendido
EXTENSION_THRESHOLD = 1.3


def _distance(p1: tuple, p2: tuple) -> float:
    """Distancia euclidiana entre dos puntos (id, x, y)."""
    return math.sqrt((p1[1] - p2[1]) ** 2 + (p1[2] - p2[2]) ** 2)


def _is_finger_extended(landmarks: dict, tip_id: int, mcp_id: int, wrist: tuple) -> bool:
    """Determina si un dedo está extendido comparando distancias a la muñeca."""
    tip = landmarks[tip_id]
    mcp = landmarks[mcp_id]
    tip_dist = _distance(tip, wrist)
    mcp_dist = _distance(mcp, wrist)

    # Evitar división por cero
    if mcp_dist < 1:
        return False

    return tip_dist > mcp_dist * EXTENSION_THRESHOLD


class GestureRecognizer:
    def __init__(self):
        pass

    def recognize(self, landmark_list: list) -> Gesture:
        """
        Recibe una lista de (id, x, y) en píxeles y retorna el gesto detectado.

        Lógica:
        - OPEN_PALM:   los 5 dedos extendidos
        - CLOSED_FIST: los 5 dedos cerrados
        - POINT_UP:    solo índice extendido, apuntando arriba (tip.y < wrist.y)
        - POINT_DOWN:  solo índice extendido, apuntando abajo (tip.y > wrist.y)
        """
        if not landmark_list or len(landmark_list) < 21:
            return Gesture.NONE

        # Convertir lista a diccionario {id: (id, x, y)} para acceso rápido
        landmarks = {lm[0]: lm for lm in landmark_list}
        wrist = landmarks[WRIST]

        # Evaluar extensión de cada dedo
        extended = []
        for tip_id, mcp_id in zip(FINGER_TIPS, FINGER_MCPS):
            extended.append(_is_finger_extended(landmarks, tip_id, mcp_id, wrist))

        fingers_up = sum(extended)

        # Clasificación de gestos
        if fingers_up == 5:
            return Gesture.OPEN_PALM

        if fingers_up == 0:
            return Gesture.CLOSED_FIST

        # Solo el índice extendido (extended[1] = índice)
        if extended[1] and fingers_up == 1:
            index_tip = landmarks[INDEX_TIP]
            # En coordenadas de pantalla: Y menor = más arriba
            if index_tip[2] < wrist[2]:
                return Gesture.POINT_UP
            else:
                return Gesture.POINT_DOWN

        return Gesture.NONE
