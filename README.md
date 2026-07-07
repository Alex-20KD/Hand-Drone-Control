# Hand Drone Control 🖐️🚁

Control de dron mediante gestos de mano usando visión por computadora.

## Descripción

Este proyecto permite controlar un dron (inicialmente DJI Tello) a través de gestos
detectados con la cámara, usando MediaPipe para el reconocimiento de landmarks de mano
y traduciendo esos gestos en comandos de vuelo.

## Arquitectura

```
Cámara → OpenCV (captura) → MediaPipe Hands (landmarks) → Reconocedor de gestos → Comandos → Dron
```

## Estructura del proyecto

```
hand-drone-control/
├── src/
│   ├── hand_tracker.py      # Detección de landmarks con MediaPipe
│   ├── gesture_recognizer.py # Lógica de interpretación de gestos
│   ├── drone_controller.py   # Wrapper de comandos al dron (djitellopy)
│   └── main.py               # Punto de entrada, loop principal
├── tests/                     # Pruebas unitarias
├── docs/                      # Documentación adicional
├── assets/                    # Imágenes, gifs, capturas de demo
├── requirements.txt
└── README.md
```

## Requisitos

- Python 3.9+
- Dron DJI Tello (o compatible con `djitellopy`)
- Webcam (para desarrollo/pruebas sin dron)

## Instalación

```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Uso

```bash
# Modo simulación (solo cámara, sin dron conectado)
python src/main.py --simulate

# Modo con dron conectado
python src/main.py
```

## Gestos planeados (fase inicial)

| Gesto              | Acción           |
|--------------------|------------------|
| Mano abierta       | Despegar         |
| Puño cerrado       | Aterrizar        |
| Mano arriba/abajo  | Subir/bajar      |
| Mano izq/der       | Yaw izq/der      |
| Mano adelante/atrás| Avanzar/retroceder |

## Roadmap

- [x] Inicialización del proyecto
- [ ] Detección de landmarks de mano (MediaPipe)
- [ ] Reconocimiento de gestos básicos
- [ ] Integración con djitellopy (modo simulación)
- [ ] Integración con dron real
- [ ] Suavizado de control / filtrado de falsos positivos
- [ ] Documentación de gestos y demo en video

## Licencia

MIT
