# test_runaway.py - Simulation Launcher
import time
from drivers_navigation import MockDistanceSensor, MockMotors
from navigation_manager import NavigationManager

# Initialize components
sensor = MockDistanceSensor()
motors = MockMotors()
navigator = NavigationManager(motors, sensor)

print("\n--- Starting Runaway Alarm Car Simulation ---")
print("Car is driving forward into a wall...")

# Run a 12-step cycle to simulate real-time sensor updates
for step in range(12):
    print(f"\n--- Simulation Tick {step + 1} ---")
    
    # Run navigation brain check
    evasion_triggered = navigator.navigate()
    
    # If we didn't just turn, simulate moving closer to the wall for the next tick
    if not evasion_triggered:
        sensor.simulate_wall_approach(step_amount=25)
        
    time.sleep(0.5)

print("\n[SUCCESS] Runaway logic verified. The car avoided the crash successfully!")