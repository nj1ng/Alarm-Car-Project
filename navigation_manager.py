# navigation_manager.py - Obstacle Avoidance Logic
import time

class NavigationManager:
    def __init__(self, motor_driver, distance_sensor):
        self.motors = motor_driver
        self.sensor = distance_sensor
        # Set a safe threshold in cm. If closer than this, execute evasion.
        self.CRITICAL_DISTANCE = 20 

    def navigate(self):
        """Checks surroundings and commands motors accordingly"""
        distance = self.sensor.get_distance_cm()
        print(f"[NAV] Current distance to wall: {distance} cm")

        if distance <= self.CRITICAL_DISTANCE:
            print(f"[NAV] CRITICAL: Obstacle detected at {distance} cm! Initiating evasion maneuver.")
            
            # 1. Stop immediately to avoid crashing
            self.motors.stop()
            time.sleep(0.2)
            
            # 2. Back up a tiny bit
            self.motors.reverse(speed=60)
            time.sleep(0.4)
            
            # 3. Spin away from the obstacle
            self.motors.turn_left(duration_ms=600)
            self.motors.stop()
            time.sleep(0.1)
            
            # 4. Force the simulated sensor to clear up after turning
            self.sensor.simulate_clear_path()
            return True # Evasion executed
        else:
            # Path is clear, keep rolling
            self.motors.move_forward(speed=75)
            return False # Normal cruising