# drivers_puzzle.py - Keypad Matrix Simulation
import time

class MockKeypadMatrix:
    """Simulates scanning a 2x3 Matrix Keypad (Pins 7,13 and 4,5,6)"""
    def __init__(self):
        self.row_pins = [7, 13]
        self.col_pins = [4, 5, 6]
        
        # Grid map matching your teammate's spreadsheet configuration
        self.button_map = {
            (1, 1): "1", (1, 2): "3", (1, 3): "5",
            (2, 1): "2", (2, 2): "4", (2, 3): "6"
        }
        print(f"[HARDWARE] Keypad Matrix Initialized (Rows: {self.row_pins}, Cols: {self.col_pins})")

    def get_pressed_key(self):
        """Simulates waiting for a manual user terminal entry as a button press"""
        try:
            user_input = input("\n[KEYPAD] Press a key (1-6) or type 'exit': ").strip()
            if user_input in ["1", "2", "3", "4", "5", "6"]:
                return user_input
            elif user_input.lower() == 'exit':
                return 'EXIT'
        except EOFError:
            return None
        return None
    