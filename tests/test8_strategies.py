import pyhook
from pyhook import ExecutionStrategy

def processor_a(data):
    print(f"[PROCESSOR A] {data}")
    return f"A:{data}"

def processor_b(data):
    print(f"[PROCESSOR B] {data}")
    return f"B:{data}"

def processor_c(data):
    print(f"[PROCESSOR C] {data}")
    return f"C:{data}"

def error_processor(data):
    if data == "fail":
        raise RuntimeError("Processor failed!")
    print(f"[ERROR PROCESSOR] {data}")
    return f"ERROR:{data}"

def conditional_processor(data):
    if isinstance(data, str) and len(data) > 5:
        print(f"[CONDITIONAL] Processing long string: {data}")
        return f"LONG:{data}"
    return None

def main():
    print("=== Test 8: Advanced Execution Strategies Demo ===")
    
    # Register processors
    pyhook.use("sequential_test", processor_a)
    pyhook.use("sequential_test", processor_b) 
    pyhook.use("sequential_test", processor_c)
    
    pyhook.use("parallel_test", processor_a)
    pyhook.use("parallel_test", processor_b)
    pyhook.use("parallel_test", processor_c)
    
    pyhook.use("error_test", processor_a)
    pyhook.use("error_test", error_processor)
    pyhook.use("error_test", processor_c)
    
    pyhook.use("conditional_test", conditional_processor)
    pyhook.use("conditional_test", processor_a)
    
    print("\n--- Sequential Execution (Default) ---")
    results = pyhook.trigger("sequential_test", "hello")
    print(f"Results: {results}")
    
    print("\n--- Parallel Execution ---")
    results = pyhook.trigger("parallel_test", "world", _strategy=ExecutionStrategy.PARALLEL)
    print(f"Parallel Results: {results}")
    
    print("\n--- Fail Fast Strategy ---")
    try:
        results = pyhook.trigger("error_test", "fail", _strategy=ExecutionStrategy.FAIL_FAST)
        print(f"Fail Fast Results: {results}")
    except Exception as e:
        print(f"[ERROR] Fail fast caught: {e}")
    
    print("\n--- Ignore Errors Strategy ---")
    results = pyhook.trigger("error_test", "fail", _strategy=ExecutionStrategy.IGNORE_ERRORS)
    print(f"Ignore Errors Results: {results}")
    
    print("\n--- Conditional Execution & Return Values ---")
    
    # Short string - conditional won't trigger
    results = pyhook.trigger_with_return("conditional_test", "hi")
    print(f"Short string results: {results}")
    
    # Long string - conditional will trigger
    results = pyhook.trigger_with_return("conditional_test", "hello_world")
    print(f"Long string results: {results}")
    
    print("\n--- Testing Once Hooks ---")
    pyhook.use_once("once_event", lambda x: print(f"[ONCE] This runs once: {x}"))
    
    print("First trigger:")
    pyhook.trigger("once_event", "first")
    
    print("Second trigger (should not execute):")
    pyhook.trigger("once_event", "second")
    
    print("\n--- Testing Priority with Return Values ---")
    pyhook.use("priority_return", lambda x: f"LOW:{x}", priority=pyhook.HookPriority.LOW)
    pyhook.use("priority_return", lambda x: f"HIGH:{x}", priority=pyhook.HookPriority.HIGH)
    pyhook.use("priority_return", lambda x: f"NORMAL:{x}", priority=pyhook.HookPriority.NORMAL)
    
    results = pyhook.trigger_with_return("priority_return", "test")
    print(f"Priority-ordered results: {results}")

if __name__ == "__main__":
    main()
