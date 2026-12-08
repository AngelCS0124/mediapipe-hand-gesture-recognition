from pathlib import Path
import cv2 as cv
import sys
import time
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

def dibujar_landmarks():
    h, w, _ = frame.shape
    for hand_landmarks in result.hand_landmarks:
        for landmark in hand_landmarks:
            cx, cy = int(landmark.x * w), int(landmark.y * h)
            cv.circle(frame, (cx, cy), 5, (0, 255, 0), cv.FILLED)

    return h
    

def pulgar_arriba():
    puntas_otros_thumb = np.array([pinky_tip_y, ring_tip_y, middle_tip_y, index_tip_y])
    bases_otros_thumb = np.array([pinky_mcp_y, ring_mcp_y, middle_mcp_y, index_mcp_y])
    
    thumb_arriba = thumb_tip_y < thumb_mcp_y
    otros_dedos_cerrados_thumb = np.all(puntas_otros_thumb > bases_otros_thumb)
    thumb_highest = thumb_tip_y < np.min(puntas_otros_thumb)

    return thumb_arriba and otros_dedos_cerrados_thumb and thumb_highest

def pulgar_abajo():
    puntas_otros_thumb = np.array([pinky_tip_y, ring_tip_y, middle_tip_y, index_tip_y])
    bases_otros_thumb = np.array([pinky_mcp_y, ring_mcp_y, middle_mcp_y, index_mcp_y])
    
    thumb_abajo = thumb_tip_y > thumb_mcp_y
    otros_dedos_cerrados_thumb = np.all(puntas_otros_thumb > bases_otros_thumb)
    thumb_lowest = thumb_tip_y > np.max(puntas_otros_thumb)

    return thumb_abajo and otros_dedos_cerrados_thumb and thumb_lowest

def signo_de_paz():
    puntas_otros_index_middle = np.array([pinky_tip_y, ring_tip_y])
    bases_otros_index_middle = np.array([pinky_mcp_y, ring_mcp_y])
    
    index_arriba = index_tip_y < index_mcp_y
    middle_arriba = middle_tip_y < middle_mcp_y
    
    otros_dedos_cerrados_index_middle = np.all(puntas_otros_index_middle > bases_otros_index_middle)

    return index_arriba and middle_arriba and otros_dedos_cerrados_index_middle

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "hand-landmarker.task"

if not MODEL_PATH.exists():
    raise FileNotFoundError(f"Archivo del modelo no encontrado en la ruta: {MODEL_PATH}. Asegúrate de que el archivo 'hand-landmarker.task' esté presente en el directorio del proyecto.")

base_options = python.BaseOptions(model_asset_path=str(MODEL_PATH))
options = vision.HandLandmarkerOptions(
    base_options=base_options,
    running_mode=vision.RunningMode.VIDEO
)

with vision.HandLandmarker.create_from_options(options) as landmarker:
    cap = cv.VideoCapture(0)
    frame_index = 0 

    while cap.isOpened():
        success, frame = cap.read()
        if not success: break

        frame = cv.flip(frame, 1)
        rgb_frame = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame) 
        
        frame_index += 1
        result = landmarker.detect_for_video(mp_image, frame_index)

        if result.hand_landmarks:

            h = dibujar_landmarks()

            pinky_tip_y = (result.hand_landmarks[0][20].y) * h
            pinky_mcp_y = (result.hand_landmarks[0][17].y) * h
                
            ring_tip_y = (result.hand_landmarks[0][16].y) * h
            ring_mcp_y = (result.hand_landmarks[0][13].y) * h
                
            middle_tip_y = (result.hand_landmarks[0][12].y) * h
            middle_dip_y = (result.hand_landmarks[0][11].y) * h
            middle_pip_y = (result.hand_landmarks[0][10].y) * h
            middle_mcp_y = (result.hand_landmarks[0][9].y) * h
                
            index_tip_y = (result.hand_landmarks[0][8].y) * h
            index_dip_y = (result.hand_landmarks[0][7].y) * h
            index_pip_y = (result.hand_landmarks[0][6].y) * h
            index_mcp_y = (result.hand_landmarks[0][5].y) * h
                
            thumb_tip_y = (result.hand_landmarks[0][4].y) * h
            thumb_mcp_y = (result.hand_landmarks[0][2].y) * h

            if (pulgar_arriba()):
                img = cv.imread("img/gestos/gato-like.jpg")
                if img is None:
                    sys.exit("Could not read the image.")
                r_img = cv.resize(img, (300, 300))
                cv.imshow("Ventana", r_img)
            elif (pulgar_abajo()):
                img = cv.imread("img/gestos/rocky-like.jpg")
                if img is None:
                    sys.exit("Could not read the image.")
                r_img = cv.resize(img, (300, 300))
                cv.imshow("Ventana", r_img)
            elif (signo_de_paz()):
                img = cv.imread("img/gestos/rocky-peace.jpg")
                if img is None:
                    sys.exit("Could not read the image.")
                r_img = cv.resize(img, (300, 300))
                cv.imshow("Ventana", r_img)
            else:
                if not cv.getWindowProperty("Ventana", cv.WND_PROP_VISIBLE) < 1:
                    cv.destroyWindow("Ventana")

        cv.imshow('win', frame)
        if cv.waitKey(1) & 0xFF == ord('c'): break

    cap.release()
    cv.destroyAllWindows()