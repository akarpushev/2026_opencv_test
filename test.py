import cv2

# Открываем камеру (0 - обычно встроенная камера)
cap = cv2.VideoCapture(0)

# Проверяем, открылась ли камера
if not cap.isOpened():
    print("Ошибка: Не удалось открыть камеру!")
    exit()

# Получаем информацию о кадре (первый кадр)
ret, first_frame = cap.read()
if ret:
    print("=== Информация о камере ===")
    print(f"Камера успешно открыта")
    print(f"Размер кадра: {first_frame.shape}")
    print(f"Тип данных: {first_frame.dtype}")
    print(f"Ширина: {first_frame.shape[1]} пикселей")
    print(f"Высота: {first_frame.shape[0]} пикселей")
    print(f"Количество каналов: {first_frame.shape[2] if len(first_frame.shape) > 2 else 1}")
    print("==========================")
    print("Управление: 'q' - выход, 's' - сохранить фото")
else:
    print("Ошибка: Не удалось получить первый кадр")
    cap.release()
    exit()

while True:
    # Захватываем кадр
    ret, frame = cap.read()

    if not ret:
        print("Ошибка: Не удалось получить кадр")
        break

    # Показываем кадр (без вывода информации в консоль)
    cv2.imshow('Камера ноутбука', frame)

    # Обработка нажатий клавиш
    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):  # Выход по 'q'
        print("Выход из программы")
        break
    elif key == ord('s'):  # Сохранить фото по 's'
        filename = 'photo_from_camera.jpg'
        cv2.imwrite(filename, frame)
        print(f"Фото сохранено как '{filename}'")

# Освобождаем камеру и закрываем окна
cap.release()
cv2.destroyAllWindows()