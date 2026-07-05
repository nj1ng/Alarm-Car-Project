# drivers_alarm.py - Mock Hardware for Laptop Simulation
import time

class MockRTC:
    """Simulates the DS3231 Real-Time Clock on I2C (Pins 8 & 9)"""
    def __init__(self):
        # Start the mock clock at 06:59:55 AM
        self.current_hours = 6
        self.current_minutes = 59
        self.current_seconds = 55

    def get_time(self):
        """Simulates time passing forward every time it's called"""
        self.current_seconds += 1
        if self.current_seconds >= 60:
            self.current_seconds = 0
            self.current_minutes += 1
        if self.current_minutes >= 60:
            self.current_minutes = 0
            self.current_hours += 1
            
        # Return time tuple: (hours, minutes, seconds)
        return (self.current_hours, self.current_minutes, self.current_seconds)


class MockAudio:
    """Simulates the MAX98357A I2S Audio Amp (Pins 15, 16, 17)"""
    def play_chunk(self):
        """Simulates streaming 512 bytes of sound data directly to the DAC"""
        # In real life, this writes to the I2S DMA buffer.
        # Here, we just print a subtle indicator to prove it's streaming.
        print(".", end="", flush=True)