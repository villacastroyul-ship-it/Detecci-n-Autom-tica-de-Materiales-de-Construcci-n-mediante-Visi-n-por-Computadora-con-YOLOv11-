from ultralytics import YOLO
import cv2
import numpy as np


MATERIALS = (
    "LADRILLO KING KONG 18 HUECOS",
    "HUINCHA",
    "BADILEJO",
)
MODEL_CLASS_TO_MATERIAL = {
    "ladrillo": MATERIALS[0],
    MATERIALS[0].casefold(): MATERIALS[0],
    "huincha": MATERIALS[1],
    "badilejo": MATERIALS[2],
}

# Colores BGR para OpenCV
GREEN = (0, 255, 0)
YELLOW = (0, 255, 255)
BRIGHT_RED = (0, 0, 255)


def draw_panel_line(
    frame, text, y, color, font_scale=0.55, thickness=1, icon=None
):
    """Dibuja texto legible con fondo negro e iconos compatibles con OpenCV."""
    font = cv2.FONT_HERSHEY_SIMPLEX
    x = 10
    padding = 6
    icon_width = 25 if icon else 0
    max_width = frame.shape[1] - 20 - icon_width - padding * 2
    visible_text = text.replace("⚠️", "").replace("→", "").replace("✅", "")
    visible_text = visible_text.replace("Ó", "O")
    text_size, baseline = cv2.getTextSize(
        visible_text, font, font_scale, thickness
    )

    if text_size[0] > max_width:
        font_scale *= max_width / text_size[0]
        text_size, baseline = cv2.getTextSize(
            visible_text, font, font_scale, thickness
        )

    top = y
    bottom = y + text_size[1] + baseline + padding * 2
    right = min(
        frame.shape[1] - 1,
        x + text_size[0] + icon_width + padding * 2,
    )
    text_x = x + padding + icon_width

    cv2.rectangle(frame, (x, top), (right, bottom), (0, 0, 0), cv2.FILLED)
    cv2.putText(
        frame,
        visible_text,
        (text_x, top + padding + text_size[1]),
        font,
        font_scale,
        color,
        thickness,
        cv2.LINE_AA,
    )

    baseline_y = top + padding + text_size[1]
    if icon == "warning":
        center_x = x + padding + 8
        triangle = [
            (center_x, baseline_y - text_size[1] + 1),
            (center_x - 8, baseline_y - 2),
            (center_x + 8, baseline_y - 2),
        ]
        cv2.polylines(
            frame,
            [np.array(triangle, dtype=np.int32)],
            True,
            color,
            2,
            cv2.LINE_AA,
        )
        cv2.putText(
            frame,
            "!",
            (center_x - 2, baseline_y - 5),
            font,
            0.4,
            color,
            1,
            cv2.LINE_AA,
        )
    elif icon == "arrow":
        start = (x + padding, baseline_y - text_size[1] // 2)
        end = (x + padding + 17, start[1])
        cv2.arrowedLine(frame, start, end, color, 2, cv2.LINE_AA, tipLength=0.35)
    elif icon == "check":
        start_x = x + padding
        center_y = baseline_y - text_size[1] // 2
        cv2.line(
            frame,
            (start_x, center_y),
            (start_x + 6, center_y + 6),
            color,
            2,
            cv2.LINE_AA,
        )
        cv2.line(
            frame,
            (start_x + 6, center_y + 6),
            (start_x + 17, center_y - 7),
            color,
            2,
            cv2.LINE_AA,
        )

    accent_index = text.find("Ó")
    if accent_index >= 0:
        prefix = text[:accent_index]
        prefix = prefix.replace("⚠️", "").replace("→", "").replace("✅", "")
        prefix = prefix.replace("Ó", "O")
        prefix_width = cv2.getTextSize(
            prefix, font, font_scale, thickness
        )[0][0]
        letter_width = cv2.getTextSize(
            "O", font, font_scale, thickness
        )[0][0]
        accent_x = text_x + prefix_width + letter_width // 2
        accent_y = baseline_y - text_size[1]
        cv2.line(
            frame,
            (accent_x - 2, accent_y + 2),
            (accent_x + 2, accent_y - 2),
            color,
            1,
            cv2.LINE_AA,
        )
    return bottom + 5


def draw_material_status(frame, result):
    """Dibuja el estado de cada material y la alerta o confirmación general."""
    detected = {}
    model_names = model.names

    if result.boxes is not None:
        for box in result.boxes:
            class_id = int(box.cls[0].item())
            class_name = str(model_names[class_id]).strip().casefold()
            material = MODEL_CLASS_TO_MATERIAL.get(class_name)
            confidence = float(box.conf[0].item())

            if material is not None and (
                material.casefold() not in detected
                or confidence > detected[material.casefold()]
            ):
                detected[material.casefold()] = confidence

    y = 10
    for material in MATERIALS:
        confidence = detected.get(material.casefold())
        if confidence is None:
            text = "{}: NO DETECTADO".format(material)
            y = draw_panel_line(frame, text, y, YELLOW)
        else:
            text = "{}: OK ({:.0%})".format(material, confidence)
            y = draw_panel_line(frame, text, y, GREEN)

    if len(detected) < len(MATERIALS):
        y = draw_panel_line(
            frame,
            "⚠️ MATERIAL INCOMPLETO - VERIFICAR ANTES DE INICIAR",
            y,
            BRIGHT_RED,
            icon="warning",
        )
        draw_panel_line(
            frame,
            "→ REVISAR: LADRILLO KING KONG 18 HUECOS, HUINCHA Y BADILEJO ANTES DE PROCEDER",
            y,
            YELLOW,
            icon="arrow",
        )
    else:
        draw_panel_line(
            frame,
            "✅ MATERIAL COMPLETO - PUEDE INICIAR LA INSTALACIÓN",
            y,
            GREEN,
            icon="check",
        )


# Cargamos el modelo YOLO entrenado
model = YOLO(r"C:\Users\castr\Downloads\Detección_Albañilería\best.pt")

# DroidCam (verifica que la IP y puerto coincidan con tu celular)
droidcam_url = "http://10.217.9.220:4747/video"
cap = cv2.VideoCapture(droidcam_url)
cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

if cap.isOpened():
    print("Conectado a DroidCam:", droidcam_url)
else:
    print("No se pudo abrir DroidCam. Intentando con cámara web local (0)...")
    cap.release()
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
    if cap.isOpened():
        print("Conectado a cámara web local (0)")

# Verificar conexión final
if not cap.isOpened():
    print("No se pudo abrir ninguna cámara")
    exit()

window_name = "YOLO11 - Deteccion Albanileria"
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
cv2.resizeWindow(window_name, 1280, 720)

while cap.isOpened():
    # Leemos el frame del video
    ret, frame = cap.read()

    if not ret:
        print("No se pudo leer el frame")
        break

    # Realizamos la inferencia de YOLO sobre el frame con umbral de confianza
    results = model(frame, conf=0.55, imgsz=640, verbose=False)

    # Dibujamos las detecciones
    annotated_frame = results[0].plot()

    # Añadimos el panel sobre la imagen ya anotada por YOLO
    draw_material_status(annotated_frame, results[0])

    # Mostramos el resultado
    cv2.imshow(window_name, annotated_frame)

    # Presionar ESC para salir
    if cv2.waitKey(1) & 0xFF == 27:
        break

# Liberar recursos
cap.release()
cv2.destroyAllWindows()
