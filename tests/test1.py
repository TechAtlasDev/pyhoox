from pyhook import use, trigger
from .modules_test import lab1

def interpreter(data):
    print(f"[BASIC] Interpreter received data: {data}")

def calculator_initializer():
    print("[BASIC] Calculator initialized!")

def main():
    print("=== Test 1: Basic Hook System (Original) ===")
    use("on_start_calculator", interpreter)
    use("on_init_calculator", calculator_initializer)
    
    trigger("on_init_calculator")
    lab1.main()