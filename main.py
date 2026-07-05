# Updated segment for main.py 
import time
import random

from drivers_alarm import MockRTC, MockAudio
from drivers_navigation import MockDistanceSensor, MockMotors
from drivers_puzzle import MockKeypadMatrix # <-- NEW

from alarm_manager import AlarmManager
from navigation_manager import NavigationManager
from puzzle_manager import MemorySequencePuzzle, QuickMathPuzzle, ProgressiveSimonSays# <-- NEW

STATE_IDLE = "IDLE"
STATE_RUNAWAY = "RUNAWAY"
STATE_DEACTIVATING = "DEACTIVATING"

class RunawayAlarmClock:
    def __init__(self):
        self.rtc = MockRTC()
        self.audio = MockAudio()
        self.sensor = MockDistanceSensor()
        self.motors = MockMotors()
        self.keypad = MockKeypadMatrix() # <-- NEW

        self.alarm_sys = AlarmManager(self.rtc, self.audio)
        self.nav_sys = NavigationManager(self.motors, self.sensor)

        # Build an expandable pool of active puzzles
        self.puzzle_pool = [
            MemorySequencePuzzle(self.keypad),
            QuickMathPuzzle(self.keypad)
        ]

        self.current_state = STATE_IDLE
        self.capture_simulation_counter = 0 

    def run(self):
        print(f"\n--- [SYSTEM START] Clock Booted into {self.current_state} State ---")
        
        while True:
            if self.current_state == STATE_IDLE:
                is_time_to_wake_up = self.alarm_sys.check_alarm()
                if is_time_to_wake_up:
                    self.current_state = STATE_RUNAWAY
                    print(f"\n>>> [STATE TRANSITION] Changing State to: {self.current_state} <<<")
                time.sleep(1)

            elif self.current_state == STATE_RUNAWAY:
                print(f"\n--- [RUNAWAY TICK] ---")
                self.alarm_sys.play_alarm_sound()
                self.nav_sys.navigate()
                
                if self.sensor.get_distance_cm() > 20:
                    self.sensor.simulate_wall_approach(step_amount=20)

                self.capture_simulation_counter += 1
                if self.capture_simulation_counter >= 3: # Swapped to 3 ticks for quicker local testing
                    self.current_state = STATE_DEACTIVATING
                    print(f"\n>>> [STATE TRANSITION] Clock caught! Changing State to: {self.current_state} <<<")
                time.sleep(0.5)

            # ==========================================
            # UPDATED STATE 3: INTERACTIVE MULTI-PUZZLE
            # ==========================================
            elif self.current_state == STATE_DEACTIVATING:
                self.motors.stop()
                
                # Pick a random puzzle from our architecture pool!
                selected_puzzle = random.choice(self.puzzle_pool)
                print(f"\n[SYSTEM] Loading Random Challenge... Selected: {selected_puzzle.name}")
                
                # Loop until the puzzle is verified as completely solved
                solved = False
                while not solved:
                    solved = selected_puzzle.play()
                    if not solved:
                        print("[SYSTEM] Penalty! Keep trying or alarm resumes.")
                        time.sleep(1)
                
                # Reset clock back to normal morning standby parameters
                self.alarm_sys.is_alarm_ringing = False
                self.capture_simulation_counter = 0
                self.sensor.simulate_clear_path()
                
                self.current_state = STATE_IDLE
                print(f"\n>>> [STATE TRANSITION] Puzzle Solved! Resetting to: {self.current_state} <<<")
                print("\nWaiting for the next alarm schedule... (Simulation stopping to avoid infinite loop)")
                break

if __name__ == "__main__":
    clock = RunawayAlarmClock()
    clock.run()