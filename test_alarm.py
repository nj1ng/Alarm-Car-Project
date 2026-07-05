# test_alarm.py - Local Execution Script
import time
from drivers_alarm import MockRTC, MockAudio
from alarm_manager import AlarmManager

# 1. Initialize our simulated hardware
rtc = MockRTC()
audio = MockAudio()

# 2. Feed the hardware into our logic manager
alarm_system = AlarmManager(rtc, audio)

print("Starting Alarm Clock Simulation...")
print(f"Alarm target set for: {alarm_system.alarm_hours:02d}:{alarm_system.alarm_minutes:02d}")

# 3. Main running loop
while True:
    # Check if the clock hit 07:00:00 AM
    ringing = alarm_system.check_alarm()
    
    if ringing:
        # Stream audio chunks safely without storing a heavy file in memory
        alarm_system.play_alarm_sound()
        
        # Stop the local text simulation after it fires so your screen doesn't fill up
        print("\n\n[SUCCESS] Alarm component logic verified. Moving to runaway mode next!")
        break
        
    time.sleep(1) # Wait 1 second before checking the clock again