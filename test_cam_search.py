import cv2

print("Поиск доступных камер...")

# Проверяем первые 10 индексов
available_cameras = []
for i in range(2):
    cap = cv2.VideoCapture(i)
    if cap.isOpened():
        print(f"✓ Камера найдена с индексом {i}")
        available_cameras.append(i)
        # Получаем информацию о камере
        ret, frame = cap.read()
        if ret:
            print(f"  Разрешение: {frame.shape[1]}x{frame.shape[0]}")
        cap.release()
    else:
        print(f"✗ Камера с индексом {i} не найдена")

print(f"\nДоступные камеры: {available_cameras}")