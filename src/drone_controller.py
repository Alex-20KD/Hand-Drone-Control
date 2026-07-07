"""
drone_controller.py

Wrapper sobre djitellopy para desacoplar la lógica de control del SDK del dron.
Incluye un modo simulación para desarrollar sin dron físico conectado.
"""

from gesture_recognizer import Gesture


class DroneController:
    def __init__(self, simulate: bool = True):
        self.simulate = simulate
        self.drone = None
        self.is_flying = False

        if not self.simulate:
            from djitellopy import Tello
            self.drone = Tello()
            self.drone.connect()
            print(f"Batería del dron: {self.drone.get_battery()}%")

    def execute(self, gesture: Gesture):
        if gesture == Gesture.OPEN_PALM and not self.is_flying:
            self._takeoff()
        elif gesture == Gesture.CLOSED_FIST and self.is_flying:
            self._land()
        elif gesture == Gesture.POINT_UP:
            self._move("up")
        elif gesture == Gesture.POINT_DOWN:
            self._move("down")

    def _takeoff(self):
        print("[DRONE] Despegando...")
        self.is_flying = True
        if not self.simulate:
            self.drone.takeoff()

    def _land(self):
        print("[DRONE] Aterrizando...")
        self.is_flying = False
        if not self.simulate:
            self.drone.land()

    def _move(self, direction: str, distance_cm: int = 20):
        print(f"[DRONE] Moviendo: {direction}")
        if not self.simulate:
            if direction == "up":
                self.drone.move_up(distance_cm)
            elif direction == "down":
                self.drone.move_down(distance_cm)

    def close(self):
        if not self.simulate and self.is_flying:
            self._land()
