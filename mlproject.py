import cv2
import numpy as np
import random

# Use the index of the camera you want to use
camera_index = 0  # Replace 1 with the correct index of your external camera (0, 1, or 2)
cap = cv2.VideoCapture(camera_index)
score = 0

x_enemy = random.randint(50, 600)
y_enemy = random.randint(50, 400)

def enemy(image):
    global x_enemy, y_enemy
    cv2.circle(image, (x_enemy, y_enemy), 25, (0, 200, 0), 5)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Flip the frame to avoid mirror view
    frame = cv2.flip(frame, 1)

    # Convert the frame to HSV color space
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Define the color range for detecting the red object
    lower_red = np.array([0, 100, 100])
    upper_red = np.array([10, 255, 255])
    mask1 = cv2.inRange(hsv, lower_red, upper_red)

    lower_red = np.array([160, 100, 100])
    upper_red = np.array([180, 255, 255])
    mask2 = cv2.inRange(hsv, lower_red, upper_red)

    mask = mask1 + mask2

    # Find contours in the mask
    contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    if contours:
        # Get the largest contour (assuming it's the red object)
        largest_contour = max(contours, key=cv2.contourArea)
        (x, y), radius = cv2.minEnclosingCircle(largest_contour)
        center = (int(x), int(y))
        radius = int(radius)

        # Draw the detected red object
        cv2.circle(frame, center, radius, (0, 255, 0), 2)

        # Check if the red object is near the enemy
        if abs(center[0] - x_enemy) < 25 and abs(center[1] - y_enemy) < 25:
            x_enemy = random.randint(50, 600)
            y_enemy = random.randint(50, 400)
            score += 1

    # Draw the enemy
    enemy(frame)

    # Display the score
    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(frame, f'Score: {score}', (10, 30), font, 1, (0, 0, 0), 2, cv2.LINE_AA)
    # Show the frame
    cv2.putText(frame, "Press 'q' to quit the game", (10, frame.shape[0] - 10), font, 0.5, (0, 0, 0), 2, cv2.LINE_AA)
    cv2.imshow('Game For Geriatric Exercise', frame)

    if cv2.waitKey(10) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()




