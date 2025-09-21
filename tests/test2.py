import pyhoox
from pyhoox import HookPriority

def high_priority_validator(data):
    print(f"[HIGH PRIORITY] Validating: {data}")
    return True

def normal_priority_processor(data):
    print(f"[NORMAL] Processing: {data}")

def low_priority_logger(data):
    print(f"[LOW PRIORITY] Logging: {data}")

def cleanup_handler(data):
    print(f"[BACKGROUND] Cleanup after: {data}")

def main():
    print("=== Test 2: Priority System Demo ===")
    
    pyhoox.use("data_processing", cleanup_handler, priority=HookPriority.BACKGROUND)
    pyhoox.use("data_processing", normal_priority_processor, priority=HookPriority.NORMAL)
    pyhoox.use("data_processing", high_priority_validator, priority=HookPriority.HIGH)
    pyhoox.use("data_processing", low_priority_logger, priority=HookPriority.LOW)
    
    print("\nTriggering hooks (should execute in priority order):")
    pyhoox.trigger("data_processing", {"user_id": 123, "action": "login"})
    
    global_instance = pyhoox.get_global_instance()
    print(f"\nTotal hooks registered: {global_instance.get_hook_count()}")

if __name__ == "__main__":
    main()