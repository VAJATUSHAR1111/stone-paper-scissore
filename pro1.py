import cv2
import cvzone
import time
import random
from cvzone.HandTrackingModule import HandDetector

cap = cv2.VideoCapture(0)
cap.set(3, 640)  # Set width
cap.set(4, 480)  # Set height

detector = HandDetector(maxHands=1)

timer = 0
stateResult = False
startGame = False
scores = [0, 0]  # Player and AI scores

imgAI = None  # Initialize imgAI to avoid NameError

while True:
    imgBG = cv2.imread("Resources/BG.png")

    success, img = cap.read()
    imgScaled = cv2.resize(img, (0, 0), None, 0.875, 0.875)
    imgScaled = imgScaled[:, 50:380]  # Crop the image to remove unwanted parts

    # Find hands in the image
    hands, img = detector.findHands(imgScaled)

    if startGame:
        if stateResult is False:
            timer = time.time() - initialTime
            cv2.putText(imgBG, str(int(timer)), (425, 342), cv2.FONT_HERSHEY_PLAIN, 6, (255, 0, 255), 6)

            if timer > 3:  # Game ends after 3 seconds
                stateResult = True
                timer = 0

                if hands:
                    playerMove = None
                    hand = hands[0]
                    fingers = detector.fingersUp(hand)
                    if fingers == [0, 0, 0, 0, 0]:
                        playerMove = 1
                    elif fingers == [1, 1, 1, 1, 1]:
                        playerMove = 2
                    elif fingers == [0, 1, 1, 0, 0]:
                        playerMove = 3

                    randomNumber = random.randint(1, 3)
                    imgAI = cv2.imread(f'Resources/{randomNumber}.png', cv2.IMREAD_UNCHANGED)
                    imgAI = cv2.resize(imgAI, (150, 150))
                    

                    # ✅ Update scores based on winner
                    if (playerMove == 1 and randomNumber == 3) or \
                       (playerMove == 2 and randomNumber == 1) or \
                       (playerMove == 3 and randomNumber == 2):
                        scores[1] += 1  # Player wins

                    # AI WINS
                    if (playerMove == 3 and randomNumber == 1) or \
                       (playerMove == 1 and randomNumber == 2) or \
                       (playerMove == 2 and randomNumber == 3):
                        scores[0] += 1

                    

    imgScaled = cv2.resize(imgScaled, (298, 312))
    imgBG[178:490, 592:890] = imgScaled

    # ✅ Overlay AI move only if defined and game result ready
    if stateResult and imgAI is not None:
        imgBG = cvzone.overlayPNG(imgBG, imgAI, (150, 240))

    # ✅ Always draw scores and show image
    cv2.putText(imgBG, str(scores[0]), (300,168), cv2.FONT_HERSHEY_PLAIN, 4, (0, 0, 0), 4)
    cv2.putText(imgBG, str(scores[1]), (830,168), cv2.FONT_HERSHEY_PLAIN, 4, (0, 0, 0), 4)
    cv2.imshow("BG", imgBG)

    key = cv2.waitKey(1)
    if key == ord('s'):
        startGame = True
        initialTime = time.time()
        stateResult = False
    elif key == ord('q'):
        break
