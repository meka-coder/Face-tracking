import cv2 
import numpy as np 
import time 
from collections import deque
import serial as ser

# Filter setup
FILTER_SIZE = 5
x_filter = deque(maxlen=FILTER_SIZE)
y_filter = deque(maxlen=FILTER_SIZE)
w_filter = deque(maxlen=FILTER_SIZE)   
h_filter = deque(maxlen=FILTER_SIZE)

MOUVEMENT_THRESHOLD = 5
last_sent_center_x = None
last_sent_center_y = None

# Arduino connection setting
try:
    arduino = ser.Serial(port='COM3', baudrate=9600, timeout=0.1)
    time.sleep(2)
    print('The Arduino has been connected.')
except Exception as e:
    print(f"Warning: could not connect to the Arduino ({e}). The code will run without it.")
    arduino = None  

# Face detection setup
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Optional: Flip frame horizontally for a more intuitive "mirror" feel
    frame = cv2.flip(frame, 1) 
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)
    )

    if len(faces) > 0: 
        # Only the first detected face is taken 
        (x, y, w, h) = faces[0]

        # Add current readings to the filters
        x_filter.append(x)
        y_filter.append(y)
        w_filter.append(w)
        h_filter.append(h)

        # Calculate the median for each coordinate to filter out noise 
        f_x = int(np.median(x_filter))
        f_y = int(np.median(y_filter))
        f_w = int(np.median(w_filter))
        f_h = int(np.median(h_filter))

        # Calculate the center of the filtered face 
        center_x = f_x + (f_w // 2)
        center_y = f_y + (f_h // 2)

        # Draw the filtered rectangle and center on the screen 
        cv2.rectangle(frame, (f_x, f_y), (f_x + f_w, f_y + f_h), (0, 255, 0), 2)
        cv2.circle(frame, (center_x, center_y), 5, (0, 0, 255), -1)

        # Filtering Logic and Duplication Prevention 
        if last_sent_center_x is None or last_sent_center_y is None:
            changed = True
        else:
            # Check if the Movement exceeded the defined threshold
            changed = (abs(center_x - last_sent_center_x) > MOUVEMENT_THRESHOLD) or \
                      (abs(center_y - last_sent_center_y) > MOUVEMENT_THRESHOLD)
        
        if changed: 
            if arduino and arduino.is_open: 
                data_string = f"{center_x},{center_y}\n"
                arduino.write(data_string.encode())
            
            # Update the last sent values
            last_sent_center_x = center_x
            last_sent_center_y = center_y    

    # Read from Arduino (Moved outside face detection so it clears the buffer regardless)
    if arduino and arduino.in_waiting > 0:
        try:
            arduino_response = arduino.readline().decode('utf-8').strip()
            if arduino_response:
                print(f"Arduino Says: {arduino_response}")
        except:
            pass

    # Moved OUTSIDE the face detection loop to prevent freezing
    cv2.imshow('Offline Face detection', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()