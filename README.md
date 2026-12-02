# Detección Automática de Materiales de Construcción con YOLOv11

## 📌 Problema
En los trabajos de albañilería, el control de qué materiales y herramientas se encuentran disponibles en la zona de trabajo se realiza de manera manual y visual. Este proceso consume tiempo, depende de la atención del personal y es propenso a omisiones y errores de conteo. Se plantea entonces la pregunta: ¿es posible identificar automáticamente, a partir de imágenes y video en tiempo real, los materiales presentes durante un trabajo de albañilería?

## 🎯 Objetivo
Desarrollar un modelo de detección de objetos basado en YOLOv11 capaz de identificar ladrillos King Kong de 18 huecos, huinchas y badilejos en imágenes y video de trabajos de albañilería.

## 👥 Integrantes
- **Castro Villanueva Yul Airton** — U24218971
- **Crisanto Valencia Korianka Yasumi** — U24208417
- **Juarez Litano Antony Daniel** — U24201705

## 💻 Tecnologías Utilizadas
- **YOLOv11** — Modelo de detección de objetos en tiempo real
- **Roboflow** — Plataforma para anotación y gestión del conjunto de datos
- **Python** — Lenguaje de programación
- **Ultralytics** — Librería para el uso de YOLO
- **OpenCV / DroidCam** — Acceso a cámara y procesamiento de video
- **HTML / CSS** — Interfaz web de presentación de resultados

## 📊 Resultados
El modelo fue evaluado con un conjunto de datos independiente, obteniendo los siguientes resultados:

| Métrica | Valor |
|---------|-------|
| **mAP@50** | 97.2% |
| **Precisión** | 99.1% |
| **Recall** | 98.1% |
| **F1-Score** | 98.6% |

Estos resultados demuestran que el modelo es capaz de identificar correctamente los tres objetos con alta confiabilidad, funcionando de manera efectiva incluso cuando aparecen varios objetos simultáneamente en la misma escena.


> 📂 Las capturas completas se encuentran en la carpeta `Imagenes/` de este repositorio.
