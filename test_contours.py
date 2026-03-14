import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # 1. Превращаем в ч/б
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # 2. Делаем бинарное (только черное и белое)
    _, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

    # 3. Ищем контуры
    contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # 4. Рисуем все найденные контуры
    cv2.drawContours(frame, contours, -1, (0, 255, 0), 2)

    # 5. Информация
    print(f"Найдено объектов: {len(contours)}")

    cv2.imshow('Contours', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()