import parallel
import time

# Initialize the parallel port
p = parallel.Parallel()

# Hexadecimal values for the pins
BUZZER_ONLY = 0x01  # Pin 2 (Data 0)
LED_ONLY    = 0x02  # Pin 3 (Data 1)
BOTH_ON     = 0x03  # Pin 2 AND Pin 3 together (0x01 + 0x02)
BOTH_OFF    = 0x00  # Turn everything off

print("LPT Obstacle Detector with LED & Buzzer Running...")

try:
    while True:
        # Read Pin 10 (ACK). 
        # Returns 0 if an obstacle pulls it LOW, 1 if the path is clear.
        obstacle_detected = not p.getInAcknowledge() 

        if obstacle_detected:
            print("Obstacle! LED Blinking & Buzzer Beeping!")
            
            # Send the signal to turn BOTH Pin 2 (Buzzer) and Pin 3 (LED) ON
            p.setData(BOTH_ON) 
            time.sleep(0.15)    # Duration of the flash and beep
            
            # Turn both off to create a pulsing/blinking effect
            p.setData(0x01)
            time.sleep(0.15)    # Pause between flashes
            
        else:
            # If no obstacle, ensure both are turned off
            p.setData(BOTH_OFF)
            time.sleep(0.05)    # Small delay to keep CPU usage low

except KeyboardInterrupt:
    # Safe exit on Ctrl+C
    p.setData(BOTH_OFF)
    print("\nProgram stopped safely.")
