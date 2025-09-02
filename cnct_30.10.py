import socket

# הגדרת פרמטרים לחיבור
host = '192.168.30.10'  # כתובת ה-IP
port = 878  # מספר הפורט

try:
    # יצירת סוקט
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # ניסיון להתחבר לשרת
    client_socket.connect((host, port))
    print(f"Connected to {host}:{port}")

    # שליחת הודעה (אופציונלי)
    message = "GetEncryptKey"
    client_socket.sendall(message.encode('utf-8'))

    # קבלת תגובה (אופציונלי)
    response = client_socket.recv(1024)  # קבלת עד 1024 בתים
    print(f"Received from server: {response.decode('utf-8')}")

    # סגירת החיבור
    client_socket.close()
except Exception as e:
    print(f"Error: {e}")
