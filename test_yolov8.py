import cv2
from ultralytics import YOLO

model = YOLO(r'D:\Amar\yolo\runs\detect\train4\weights\best.pt')

coin_values = {
    0: 0.5,
    1: 1.0,
    2: 0.25
}

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame )

    total_amount = 0.0

    for result in results:
        for box in result.boxes:
            cls_id = int(box.cls[0])

            if cls_id in coin_values:
                total_amount += coin_values[cls_id]

            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

    text = f"Total: {total_amount} Pound"
    cv2.rectangle(frame, (10, 10), (400, 60), (255, 255, 255), -1)
    cv2.putText(frame, text, (20, 50), cv2.FONT_HERSHEY_SIMPLEX,
                1.2, (0, 0, 255), 3)

    cv2.imshow('Egyptian Coins Detection', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()