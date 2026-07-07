"""
main.py

Punto de entrada del proyecto. Captura video, detecta landmarks de mano,
reconoce gestos y envía comandos al dron (o simula si no hay dron conectado).

Uso:
    python src/main.py --simulate
    python src/main.py
"""

import argparse
import cv2

from hand_tracker import HandTracker
from gesture_recognizer import GestureRecognizer
from drone_controller import DroneController


def parse_args():
    parser = argparse.ArgumentParser(description="Control de dron por gestos de mano")
    parser.add_argument(
        "--simulate",
        action="store_true",
        help="Corre sin dron conectado, solo muestra detección por cámara",
    )
    parser.add_argument(
        "--camera-index",
        type=int,
        default=0,
        help="Índice de la cámara a usar (default: 0)",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    cap = cv2.VideoCapture(args.camera_index)
    tracker = HandTracker(max_hands=1)
    recognizer = GestureRecognizer()
    controller = DroneController(simulate=args.simulate)

    print("Presiona 'q' para salir.")

    try:
        while True:
            success, frame = cap.read()
            if not success:
                print("No se pudo leer de la cámara.")
                break

            frame = cv2.flip(frame, 1)
            frame, results = tracker.find_hands(frame)
            landmarks = tracker.get_landmark_list(frame, results)

            gesture = recognizer.recognize(landmarks)
            controller.execute(gesture)

            cv2.putText(
                frame, f"Gesto: {gesture.value}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2
            )
            cv2.imshow("Hand Drone Control", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()
        tracker.close()
        controller.close()


if __name__ == "__main__":
    main()
