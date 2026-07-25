import cv2
import mediapipe as mp
import pyautogui
import time
import numpy as np
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)
cam = cv2.VideoCapture(0)
screen_w, screen_h = pyautogui.size()
last_left_click_time = 0
last_right_click_time = 0
click_cooldown = 1.0  
smooth_factor = 5
pos_buffer = []
def eye_aspect_ratio(top, bottom, left, right):
    vertical = abs(top.y - bottom.y)
    horizontal = abs(left.x - right.x)
    return vertical / horizontal
def smooth_coordinates(new_x, new_y):
    pos_buffer.append((new_x, new_y))
    if len(pos_buffer) > smooth_factor:
        pos_buffer.pop(0)
    avg_x = int(np.mean([p[0] for p in pos_buffer]))
    avg_y = int(np.mean([p[1] for p in pos_buffer]))
    return avg_x, avg_y
while True:
    _, frame = cam.read()
    frame = cv2.flip(frame, 1)
    frame_h, frame_w, _ = frame.shape
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = face_mesh.process(rgb_frame)
    if result.multi_face_landmarks:
        landmarks = result.multi_face_landmarks[0].landmark
        iris = landmarks[475]
        screen_x = int(iris.x * screen_w)
        screen_y = int(iris.y * screen_h)
        smooth_x, smooth_y = smooth_coordinates(screen_x, screen_y)
        pyautogui.moveTo(smooth_x, smooth_y)
        iris_x = int(iris.x * frame_w)
        iris_y = int(iris.y * frame_h)
        cv2.circle(frame, (iris_x, iris_y), 4, (255, 255, 255), -1)
        left_top = landmarks[145]
        left_bottom = landmarks[159]
        left_left = landmarks[133]
        left_right = landmarks[243]
        left_ratio = eye_aspect_ratio(left_top, left_bottom, left_left, left_right)
        if left_ratio < 0.18:  
            current_time = time.time()
            if current_time - last_left_click_time > click_cooldown:
                pyautogui.click(button='left')
                print("Left Click")
                last_left_click_time = current_time
        right_top = landmarks[386]
        right_bottom = landmarks[374]
        right_left = landmarks[362]
        right_right = landmarks[263]
        right_ratio = eye_aspect_ratio(right_top, right_bottom, right_left, right_right)
        if right_ratio < 0.18:
            current_time = time.time()
            if current_time - last_right_click_time > click_cooldown:
                pyautogui.click(button='right')
                print("Right Click")
                last_right_click_time = current_time
    cv2.imshow("Eye Controlled Mouse", frame)
    if cv2.waitKey(1) == 27:
        break
cam.release()
cv2.destroyAllWindows()
