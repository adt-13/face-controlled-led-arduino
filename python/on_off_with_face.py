import cv2
import mediapipe as mp
import serial

arduino_port = 'COM5'
baud_rate = 9600
arduino = serial.Serial(port=arduino_port, baudrate=baud_rate, timeout=0.1)
    
cam = cv2.VideoCapture(0)
face_mesh = mp.solutions.face_mesh.FaceMesh()

LEFT_THRESHOLD_PERCENT = 0.45  
RIGHT_THRESHOLD_PERCENT = 0.55 

while True:
    _, frame = cam.read()
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    output = face_mesh.process(rgb_frame)
    landmark_points = output.multi_face_landmarks
    frame_h, frame_w, _ = frame.shape

    if landmark_points:
        landmarks = landmark_points[0].landmark
        nose_tip = landmarks[1]
        nose_x = nose_tip.x 

        command = ''

        if nose_x < LEFT_THRESHOLD_PERCENT:
            command = 'L'
        elif nose_x > RIGHT_THRESHOLD_PERCENT:
            command = 'R'
        else:
            command = 'C'

        if arduino and command:
            arduino.write(command.encode())
            print(f"Nose Position: {nose_x:.2f}, Command Sent: {command}")

        left_line_x = int(frame_w * LEFT_THRESHOLD_PERCENT)
        right_line_x = int(frame_w * RIGHT_THRESHOLD_PERCENT)

        cv2.line(frame, (left_line_x, 0), (left_line_x, frame_h), (255, 0, 0), 1)  
        cv2.line(frame, (right_line_x, 0), (right_line_x, frame_h), (0, 0, 255), 1) 

    cv2.imshow('Face Direction Control', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
if arduino:
    arduino.write('C'.encode()) 
    arduino.close()
    