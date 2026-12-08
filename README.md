# mediapipe-hand-gesture-recognition

Este proyecto utiliza la tarea `Hand Landmarker` de Google MediaPipe para detectar y obtener los puntos de referencia (*landmarks*) de una mano captada mediante la cámara.

A partir de la información obtenida, se realiza el reconocimiento de tres gestos:

- Signo de like
- Signo de dislike
- Signo de paz

El reconocimiento se implementa mediante condiciones sencillas basadas en la posición de determinados landmarks. Para ello, se comparan sus coordenadas en el eje Y con el fin de identificar cuál de los tres gestos se está realizando.

Una vez reconocido un gesto, el programa muestra una imagen predeterminada que corresponde al signo identificado.

A continuación, se muestran algunas capturas de pantalla del funcionamiento del programa y de los tres gestos reconocidos.

### Signo de like - Ejecución
![signo de like en ejecución](/img/capturas_ejecucion/like.png)

### Signo de dislike - Ejecución
![signo de dislike en ejecución](/img/capturas_ejecucion/dislike.png)

### Signo de paz - Ejecución
![signo de paz en ejecución](/img/capturas_ejecucion/paz.png)

Las imagenes que se muestran en la ejecución son almacenadas en el directorio `img/gestos/`, presente tambien en este repositorio.

Por último, en `requirements.txt` se encuentran las dependencias necesarias para la correcta ejecución del proyecto, además, se agrega la tarea de Google MediaPipe como el archivo `hand-landmarker.task`