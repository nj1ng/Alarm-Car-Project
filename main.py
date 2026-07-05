# main.py - Master State Machine for Runaway Alarm Clock
import time

# Import our simulated hardware drivers
from drivers_alarm import MockRTC, MockAudio
from drivers_navigation import MockDistanceSensor, MockMotors

# Import our logic managers
from alarm_manager import AlarmManager
from navigation_manager import NavigationManager

# Define our clear system states
STATE_IDLE = "IDLE"
STATE_RUNAWAY = "RUNAWAY"
STATE_DEACTIVATING = "DEACTIVATING"

class RunawayAlarmClock:
    def __init__(self):
        # 1. Initialize all simulated hardware components
        self.rtc = MockRTC()
        self.audio = MockAudio()
        self.sensor = MockDistanceSensor()
        self.motors = MockMotors()

        # 2. Initialize our logic managers, feeding them the hardware
        self.alarm_sys = AlarmManager(self.rtc, self.audio)
        self.nav_sys = NavigationManager(self.motors, self.sensor)

        # 3. Set the starting state
        self.current_state = STATE_IDLE
        
        # A simple countdown timer to simulate someone catching the clock 
        # after a few seconds of runaway chaos.
        self.capture_simulation_counter = 0 

    def run(self):
        print(f"\n--- [SYSTEM START] Clock Booted into {self.current_state} State ---")
        
        while True:
            # ==========================================
            # STATE 1: IDLE MODE (Waiting for Morning)
            # ==========================================
            if self.current_state == STATE_IDLE:
                # Poll the clock to see if it's time to trigger
                is_time_to_wake_up = self.alarm_sys.check_alarm()
                
                if is_time_to_wake_up:
                    self.current_state = STATE_RUNAWAY
                    print(f"\n>>> [STATE TRANSITION] Changing State to: {self.current_state} <<<")
                
                time.sleep(1) # Check time every second

            # ==========================================
            # STATE 2: RUNAWAY MODE (Escaping & Screaming)
            # ==========================================
            elif self.current_state == STATE_RUNAWAY:
                print(f"\n--- [RUNAWAY TICK] ---")
                
                # A. Keep blasting the siren over the audio amp
                self.alarm_sys.play_alarm_sound()
                
                # B. Run the obstacle avoidance navigation loops
                self.nav_sys.navigate()
                
                # Simulate moving closer to obstacles if we didn't just dodge one
                # (This forces the simulation to show wall avoidance while running)
                if self.sensor.get_distance_cm() > 20:
                    self.sensor.simulate_wall_approach(step_amount=20)

                # C. Fake tracking to simulate the user trying to catch it
                self.capture_simulation_counter += 1
                if self.capture_simulation_counter >= 5:
                    self.current_state = STATE_DEACTIVATING
                    print(f"\n>>> [STATE TRANSITION] Clock has been caught! Changing State to: {self.current_state} <<<")
                
                time.sleep(0.5)

            # ==========================================
            # STATE 3: DEACTIVATION MODE (The Puzzle Solver)
            # ==========================================
            elif self.current_state == STATE_DEACTIVATING:
                print("\n[SYSTEM] Clock is held by user. Disengaging wheels.")
                self.motors.stop()
                
                print("\n=======================================================")
                print("   [PUZZLE MODE] Enter code via keypad or mobile app!")
                print("=======================================================")
                print("[SIMULATION] Pretending user solved the puzzle...")
                time.sleep(1.5)
                
                # Reset the system back to idle
                self.alarm_sys.is_alarm_ringing = False
                self.capture_simulation_counter = 0
                self.sensor.simulate_clear_path()
                
                self.current_state = STATE_IDLE
                print(f"\n>>> [STATE TRANSITION] Puzzle Solved! Resetting to: {self.current_state} <<<")
                print("\nWaiting for the next alarm schedule... (Simulation stopping to avoid infinite loop)")
                break

# Instantiate and launch the clock program
if __name__ == "__main__":
    clock = RunawayAlarmClock()
    clock.run()