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


## Pasos para acceder al proyecto en Roboflow
### 🔗 Enlace de invitación al espacio de trabajo

> 
> **[https://app.roboflow.com/join/eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ3b3Jrc3BhY2VJZCI6IkdXTWRQSDlicHZneDhxNWhqWjBtNWFPUlZrczEiLCJyb2xlIjoib3duZXIiLCJpbnZpdGVyIjoiZGFuaWVsdG9ueXNlY3VhMDVAZ21haWwuY29tIiwiaWF0IjoxNzk1NzM1OTgzfQ.5lPuoj1qY6IZvjKqfiRbNV98zRUeV--o637AtY_4D0s](https://app.roboflow.com/join/eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ3b3Jrc3BhY2VJZCI6IkdXTWRQSDlicHZneDhxNWhqWjBtNWFPUlZrczEiLCJyb2xlIjoib3duZXIiLCJpbnZpdGVyIjoiZGFuaWVsdG9ueXNlY3VhMDVAZ21haWwuY29tIiwiaWF0IjoxNzk1NzM1OTgzfQ.5lPuoj1qY6IZvjKqfiRbNV98zRUeV--o637AtY_4D0s)**

---

### 📋 Instrucciones paso a paso:

**Paso 1 — Haz clic en el enlace**

- Copia y pega el enlace completo en tu navegador, o simplemente haz clic sobre él

**Paso 2 — Inicia sesión o crea una cuenta**

- Si ya tienes cuenta en Roboflow: selecciona **"Sign in with Google"** o **"Sign in with email"** e ingresa tus datos
- Si no tienes cuenta: elige **"Sign Up"** y regístrate con tu correo institucional

**Paso 3 — Acepta la invitación**

- Al ingresar, verás un mensaje de bienvenida al espacio de trabajo del proyecto
- Haz clic en **"Accept Invite"** o **"Unirse"** para acceder al conjunto de datos

**Paso 4 — Explora el proyecto**

- Una vez dentro, verás el nombre del proyecto: **Materiales de Albañilería**
- Podrás ver: las imágenes del dataset, las anotaciones realizadas, las versiones generadas y los modelos entrenados

**Paso 5 — Descarga el dataset (opcional)**

- Si necesitas usar las imágenes en tu propio entrenamiento, ve a la pestaña **Versions** → selecciona la versión más reciente → haz clic en **Export** → elige el formato **YOLOv11** y copia el código de descarga o el archivo weights.pt 


