"""
gesture_recognizer.py

Traduce una lista de landmarks de mano en un gesto/comando de alto nivel.

Los índices de landmarks siguen la convención de MediaPipe Hands:
https://developers.google.com/mediapipe/solutions/vision/hand_landmarker
"""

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


class GestureRecognizer:
    def __init__(self):
        pass

    def recognize(self, landmark_list: list) -> Gesture:
        """
        Recibe una lista de (id, x, y) y retorna el gesto detectado.
        TODO: implementar lógica real (distancias entre dedos, ángulos, etc.)
        Esto es un placeholder para iterar rápido en las siguientes sesiones.
        """
        if not landmark_list:
            return Gesture.NONE

        # Placeholder: aquí irá la lógica de clasificación de gestos.
        return Gesture.NONE
