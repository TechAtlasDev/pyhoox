import pyhook

@pyhook.hook("user_login", priority=pyhook.HookPriority.HIGH)
def security_check(user_id):
    print(f"[SECURITY] Checking credentials for user {user_id}")
    return True

@pyhook.hook("user_login", once=True)
def welcome_first_time(user_id):
    print(f"[WELCOME] First login detected for user {user_id}!")

@pyhook.before("calculate")
def before_calculation(a, b, operation):
    print(f"[BEFORE] About to {operation}: {a} and {b}")

@pyhook.after("calculate") 
def after_calculation(result, a, b, operation):
    print(f"[AFTER] {operation} result: {result}")

@pyhook.conditional_hook(lambda x: x > 100)
def big_number_handler(number):
    print(f"[BIG NUMBER] Handling large number: {number}")

@pyhook.hookable(before_hooks=["before_calculate"], after_hooks=["after_calculate"])
def calculate(a, b, operation="add"):
    if operation == "add":
        result = a + b
    elif operation == "multiply":
        result = a * b
    else:
        result = 0
    
    pyhook.trigger("calculate", a, b, operation)
    return result

def main():
    print("=== Test 5: Decorators Demo ===")
    
    print("\n--- Testing @hook decorator ---")
    pyhook.trigger("user_login", 123)
    print("\nSecond login (welcome should not trigger again):")
    pyhook.trigger("user_login", 123)
    
    print("\n--- Testing @before and @after decorators ---")
    result = calculate(10, 5, "add")
    print(f"Final result: {result}")
    
    print("\n--- Testing @conditional_hook ---")
    pyhook.trigger("number_processing", 50)   # Won't trigger (<=100)
    pyhook.trigger("number_processing", 150)  # Will trigger (>100)
    
    print("\n--- Testing @hookable with custom hooks ---")
    # Register custom hooks for the hookable function
    pyhook.use("before_calculate", lambda a, b, op: print(f"[CUSTOM BEFORE] {op}({a}, {b})"))
    pyhook.use("after_calculate", lambda result, a, b, op: print(f"[CUSTOM AFTER] = {result}"))
    
    result2 = calculate(7, 3, "multiply")
    print(f"Final result: {result2}")

if __name__ == "__main__":
    main()
