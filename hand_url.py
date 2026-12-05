import mediapipe as mp
from mediapipe.tasks import python
import cv2 as cv
from mediapipe.tasks.python import vision
import time
import math
import webbrowser
model_path = r"C:\Users\ASUS\Downloads\hand_landmarker.task"
yt="https://www.youtube.com/"
ig="https://www.instagram.com/"
gpt="https://chatgpt.com/"
snap = "https://www.snapchat.com/"

def finger_count(hand_landmarks):
    wrist=hand_landmarks[0]
    tips=[8,12,16,20]
    distances=[]
    fingers=0
    for i in tips:
        tip=hand_landmarks[i]
        dist = math.hypot(tip.x-wrist.x,tip.y-wrist.y)
        distances.append(dist)
    for i in distances:
        if i > 0.25:
            fingers+=1
    return fingers


def is_hand_open(hand_landmarks):
    wrist = hand_landmarks[0]
    tips=[8,12,16,20]
    distance = []
    for i in tips:
        tip = hand_landmarks[i]
        dist = math.hypot(tip.x-wrist.x,tip.y-wrist.y)
        distance.append(dist)
    avg_dist = sum(distance)/len(distance)
    return avg_dist>0.25

baseoptions = mp.tasks.BaseOptions(model_asset_path = model_path)
vissionrunningmode = mp.tasks.vision.RunningMode
options = vision.HandLandmarkerOptions(
    base_options=baseoptions,
    num_hands = 1,
    running_mode = vissionrunningmode.VIDEO
)
detector = vision.HandLandmarker.create_from_options(options)
cap = cv.VideoCapture(0,cv.CAP_DSHOW)
frame_timestamp = 0
HAND_CONNECTIONS = [
    (0,1),(1,2),(2,3),(3,4),        # Thumb
    (0,5),(5,6),(6,7),(7,8),        # Index finger
    (5,9),(9,10),(10,11),(11,12),   # Middle finger
    (9,13),(13,14),(14,15),(15,16), # Ring finger
    (13,17),(17,18),(18,19),(19,20),# Pinky
    (0,17)                          # Palm base
]

while True:
    ret,frame = cap.read()
    if not ret:
        break
    frame = cv.flip(frame,1)
    frame_timestamp+=1
    rgb_frame = cv.cvtColor(frame,cv.COLOR_BGR2RGB)
    mp_image=mp.Image(image_format=mp.ImageFormat.SRGB,data=rgb_frame)
    result = detector.detect_for_video(mp_image,frame_timestamp)
    points=[]
    
    if result.hand_landmarks:
        for h in result.hand_landmarks:
            h1,w1=frame.shape[:2]
            
            if is_hand_open(h):
                time.sleep(0.7)
                match finger_count(h):
                    case 1:
                        webbrowser.open(yt)
                        time.sleep(1)
                        break
                    case 2:
                        webbrowser.open(ig)
                        time.sleep(1)
                        break
                    case 3:
                        webbrowser.open(gpt)
                        time.sleep(1)
                    case 4:
                        webbrowser.open(snap)
                        time.sleep(1)
                        break
            for i in h:
                cx,cy=int(i.x*w1),int(i.y*h1)
                points.append((cx,cy))
                cv.circle(frame,(cx,cy),5,(0,0,255),-1)
            for i,j in HAND_CONNECTIONS:
                cv.line(frame,points[i],points[j],(0,255,0),2)
    cv.imshow("finger command",frame)
    if cv.waitKey(1) & 0xFF==27:
        break

cap.release()
cv.destroyAllWindows()
