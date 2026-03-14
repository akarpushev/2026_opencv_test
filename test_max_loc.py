import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # 1. Превращаем в ч/б для простоты
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # 2. Находим самый яркий объект (например, фонарик)
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(gray)

    # max_loc = координаты самого яркого пикселя (x, y)

    # 3. Рисуем круг на самом ярком месте
    cv2.circle(frame, max_loc, 10, (0, 255, 0), 2)

    # 4. Показываем координаты
    print(f"Объект в точке: x={max_loc[0]}, y={max_loc[1]}")

    cv2.imshow('Camera', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()