import cv2 #pip install opencv-python

cap = cv2.VideoCapture(0)
while True:
    _, frame = cap.read()
    if _:
        #print(f"{frame.shape}")
        #cv2.imshow('', frame)

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        cv2.imshow('', gray)
        key = cv2.waitKey(1) #& 0xFF
        if key == ord('q'):
            break
        elif key == ord('s'):
            file = 'photo.jpg'
            cv2.imwrite(file, frame)

    else:
        exit()

cap.release()
cv2.destroyAllWindows()