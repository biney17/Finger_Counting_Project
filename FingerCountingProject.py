import cv2
import time
import os
import HandTrackingModule as htm

# Webcam size
wCam, hCam = 640, 480

cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)

# Load finger images
folderPath = "FingerImages"
myList = os.listdir(folderPath)
print(myList)

overlayList = []
for imPath in myList:
    image = cv2.imread(f'{folderPath}/{imPath}')
    overlayList.append(image)

print(len(overlayList))

pTime = 0

# Hand detector
detector = htm.handDetector(detectionCon=0.75)

# Fingertips ids
tipIds = [4, 8, 12, 16, 20]

while True:
    success, img = cap.read()
    img = detector.findHands(img)
    lmList = detector.findPosition(img, draw=False)

    # Only count if hand detected
    if len(lmList) != 0:

        fingers = []

        # Thumb (x comparison)
        if lmList[tipIds[0]][1] > lmList[tipIds[0]-1][1]:
            fingers.append(1)
        else:
            fingers.append(0)

        # Other 4 fingers (y comparison)
        for id in range(1,5):
            if lmList[tipIds[id]][2] < lmList[tipIds[id]-2][2]:
                fingers.append(1)
            else:
                fingers.append(0)

        totalFingers = fingers.count(1)
        print(totalFingers)

        # Avoid index error if images < fingers
        if totalFingers < len(overlayList):
            overlay = cv2.resize(overlayList[totalFingers-1], (200, 200))
            img[0:200, 0:200] = overlay

        #show the number 
        cv2.rectangle(img, (20,255), (170,425), (0,255,0), cv2.FILLED)
        cv2.putText(img, str(totalFingers), (45, 375), cv2.FONT_HERSHEY_PLAIN, 10, (255, 0, 0), 25)

        # Display number on screen
        cv2.putText(img, str(totalFingers), (300, 300),
                    cv2.FONT_HERSHEY_PLAIN, 10, (255, 0, 255), 10)

    # FPS display
    cTime = time.time()
    fps = 1/(cTime - pTime) if (cTime - pTime) != 0 else 0
    pTime = cTime

    cv2.putText(img, f'FPS: {int(fps)}', (400,70),
                cv2.FONT_HERSHEY_PLAIN, 3, (255,0,0), 3)

    cv2.imshow("Finger Counter", img)
    cv2.waitKey(1)
