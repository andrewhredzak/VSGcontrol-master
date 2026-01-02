# sender.py
import serial

# This must be the TWIN port (the other one, e.g. COM11 if receiver is on COM10)
ser = serial.Serial('COM4', 115200, timeout=1)

print("Sender ready – type A or B and press Enter (or 'q' to quit)")

try:
    while True:
        txt = input("> ").strip().upper()
        if txt == 'Q':
            break
        if txt == 'A':
            ser.write(b'A')
            print("Sent → A")
        elif txt == 'B':
            ser.write(b'B')
            print("Sent → B")
        else:
            print("Only A or B please")

except KeyboardInterrupt:
    pass
finally:
    ser.close()