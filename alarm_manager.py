# alarm_manager.py - Core Alarm Logic
import time

class AlarmManager:
    def __init__(self, rtc_driver, audio_driver):
        self.rtc = rtc_driver
        self.audio = audio_driver
        self.alarm_hours = 7
        self.alarm_minutes = 0
        self.is_alarm_ringing = False

    def check_alarm(self):
        """Polls the RTC and checks if it's time to wake up"""
        hours, minutes, seconds = self.rtc.get_time()
        
        # Format printing so we can see the simulation clock running
        print(f"\n[CLOCK] Time: {hours:02d}:{minutes:02d}:{seconds:02d}")
        
        if hours == self.alarm_hours and minutes == self.alarm_minutes:
            if not self.is_alarm_ringing:
                print("\n!!! ALARM TRIGGERED !!! Time to get out of bed!")
                self.is_alarm_ringing = True
        
        return self.is_alarm_ringing

    def play_alarm_sound(self):
        """Simulates streaming audio safely in chunks to preserve your 512KB RAM"""
        if self.is_alarm_ringing:
            # Instead of loading a 2MB sound file into RAM, we loop through 
            # virtual "chunks" of data to simulate memory-safe I2S streaming.
            print("[AUDIO STREAMS] Playing siren chunk ", end="")
            for _ in range(10): 
                self.audio.play_chunk()
                time.sleep(0.05) # Simulate audio hardware pacing