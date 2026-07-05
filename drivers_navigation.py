# drivers_navigation.py - Mock Navigation Hardware
import time

class MockDistanceSensor:
    """Simulates the VL53L0X Distance Sensor on I2C (Pins 8 & 9)"""
    def __init__(self):
        # We start with a clear path ahead (100 cm away from a wall)
        self.current_distance = 100

    def get_distance_cm(self):
        """Returns the current distance to an obstacle"""
        return self.current_distance

    def simulate_wall_approach(self, step_amount):
        """Helper method to simulate the car physically moving closer to a wall"""
        self.current_distance -= step_amount
        if self.current_distance < 5:
            self.current_distance = 5
            
    def simulate_clear_path(self):
        """Helper method to simulate turning away from a wall into open space"""
        self.current_distance = 80


class MockMotors:
    """Simulates DRV8833 Motor Driver controls for Left/Right N20 Motors"""
    def __init__(self):
        # Tracking the intended hardware pins from Pin Codes.xlsx
        self.left_pwm_pin = 47
        self.left_dir_pin = 48
        self.right_pwm_pin = 21
        self.right_dir_pin = 2
        print(f"[HARDWARE] Motors ready (Pins: L_PWM={self.left_pwm_pin}, L_DIR={self.left_dir_pin}, R_PWM={self.right_pwm_pin}, R_DIR={self.right_dir_pin})")

    def move_forward(self, speed):
        print(f"[MOTORS] Driving FORWARD at speed {speed}%")

    def stop(self):
        print("[MOTORS] STOPPING both wheels!")

    def reverse(self, speed=50):
        print(f"[MOTORS] REVERSING backward at speed {speed}%")

    def turn_left(self, duration_ms=500):
        print(f"[MOTORS] SPINNING LEFT for {duration_ms}ms (Left back, Right forward)")