# puzzle_manager.py - Modular Puzzle Engine
import random
import time

class BasePuzzle:
    """The blue print that all future puzzles must follow"""
    def __init__(self, keypad_driver):
        self.keypad = keypad_driver
        self.name = "Generic Puzzle"

    def play(self):
        """Must return True if solved, False if failed"""
        raise NotImplementedError


class MemorySequencePuzzle(BasePuzzle):
    """Puzzle 1: Simon Says style number repeating sequence"""
    def __init__(self, keypad_driver):
        super().__init__(keypad_driver)
        self.name = "Simon Says Sequence"

    def play(self):
        print(f"\n--- [PUZZLE START] {self.name} ---")
        # Generate 3 random keystrokes from buttons 1 to 6
        sequence = [str(random.randint(1, 6)) for _ in range(3)]
        
        print(f"!!! MEMORIZE THIS SEQUENCE !!!: {' -> '.join(sequence)}")
        time.sleep(2.5)
        # Clear screen cushion so they can't cheat by looking up in terminal
        print("\n" * 30 + "Type the sequence back now!") 

        user_sequence = []
        for i in range(len(sequence)):
            pressed = self.keypad.get_pressed_key()
            if pressed == 'EXIT' or pressed is None:
                return False
            print(f"Recorded: {pressed}")
            user_sequence.append(pressed)

        if user_sequence == sequence:
            print("[PUZZLE] Success! Pattern matches.")
            return True
        else:
            print("[PUZZLE] WRONG SEQUENCE! Try again.")
            return False


class QuickMathPuzzle(BasePuzzle):
    """Puzzle 2: Basic Arithmetic Calculation Challenge"""
    def __init__(self, keypad_driver):
        super().__init__(keypad_driver)
        self.name = "Quick Math Challenge"

    def play(self):
        print(f"\n--- [PUZZLE START] {self.name} ---")
        num1 = random.randint(1, 3)
        num2 = random.randint(1, 3)
        correct_answer = str(num1 + num2)

        print(f"Solve this equation immediately: {num1} + {num2} = ?")
        
        pressed = self.keypad.get_pressed_key()
        if pressed == correct_answer:
            print("[PUZZLE] Correct mathematical answer!")
            return True
        else:
            print(f"[PUZZLE] Incorrect! The answer was {correct_answer}.")
            return False
class ProgressiveSimonSays(BasePuzzle):
    """Puzzle 3: A true progressive Simon Says game that grows longer with each round"""
    def __init__(self, keypad_driver, target_rounds=3):
        super().__init__(keypad_driver)
        self.name = "Progressive Simon Says"
        self.target_rounds = target_rounds

    def play(self):
        print(f"\n--- [PUZZLE START] {self.name} ---")
        print(f"You must survive {self.target_rounds} rounds of increasing length!")
        
        # Master sequence generated at the start
        full_sequence = [str(random.randint(1, 6)) for _ in range(self.target_rounds)]
        
        # Loop through each round, building up the sequence length
        for round_num in range(1, self.target_rounds + 1):
            current_round_sequence = full_sequence[:round_num]
            
            print(f"\n--- Round {round_num} of {self.target_rounds} ---")
            print(f"Watch carefully: {' -> '.join(current_round_sequence)}")
            time.sleep(1.5 + (round_num * 0.3)) # Give slightly more time for longer sequences
            
            # Clear screen cushion to hide the pattern
            print("\n" * 30 + f"Repeat Round {round_num} sequence now!")
            
            # Get the user's input sequence for this round
            for expected_key in current_round_sequence:
                pressed = self.keypad.get_pressed_key()
                if pressed == 'EXIT' or pressed is None:
                    return False
                
                print(f"Recorded: {pressed}")
                if pressed != expected_key:
                    print(f"\n[PUZZLE] STRIKE! Expected {expected_key} but you pressed {pressed}.")
                    print("The sequence resets!")
                    return False # Failed the puzzle instance, triggers a penalty/restart
                    
            print(f"[PUZZLE] Round {round_num} cleared!")
            time.sleep(0.5)

        print("\n[PUZZLE] Awesome job! You perfectly replicated the progressive sequence.")
        return True
