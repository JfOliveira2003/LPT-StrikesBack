import serial
import time

# Change 'COM3' to your port name ('COMx' on Windows or '/dev/ttyUSB0' on Linux)
PORT_NAME = '/dev/ttyS0' 

try:
    # Open serial port. Keep rtscts=False so hardware flow control doesn't take over!
    ser = serial.Serial(PORT_NAME, timeout=1, rtscts=False, dsrdtr=False)
    
    # Initialize pins to OFF
    ser.rts = False # Pin 7 (Buzzer)
    ser.dtr = False # Pin 4 (LED)

    print(f"Serial Obstacle Detector active on {PORT_NAME}...")

    while True:
        # Read the CTS line (Pin 8). 
        # Returns True if HIGH, False if LOW.
        # IR sensors usually drop to LOW (False) when detecting an obstacle.
        obstacle_detected = not ser.cts 

        if obstacle_detected:
            print("Obstacle Detected! BEEP & FLASH!")
            
            # Turn ON RTS (Buzzer) and DTR (LED)
            ser.rts = True
            ser.dtr = True
            time.sleep(0.15) # Beep duration
            
            # Turn OFF RTS and DTR
            ser.rts = False
            ser.dtr = False
            time.sleep(0.15) # Pause between beeps
            
        else:
            # Ensure outputs are turned off
            ser.rts = False
            ser.dtr = False
            time.sleep(0.05) # Small CPU saving delay

except serial.SerialException as e:
    print(f"Error opening or accessing {PORT_NAME}: {e}")
except KeyboardInterrupt:
    # Cleanup on exit
    if 'ser' in locals() and ser.is_open:
        ser.rts = False
        ser.dtr = False
        ser.close()
    print("\nProgram stopped safely.")
