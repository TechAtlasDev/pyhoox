import pyhoox
import time

def slow_processor(data):
    print(f"[SLOW] Processing {data}")
    time.sleep(0.1)  # Simulate slow processing
    return f"processed_{data}"

def fast_processor(data):
    print(f"[FAST] Processing {data}")
    return f"fast_{data}"

def error_prone_processor(data):
    if data == "error":
        raise ValueError("Intentional error for testing")
    print(f"[RISKY] Processing {data}")
    return f"risky_{data}"

def metrics_collector(data):
    print(f"[METRICS] Collecting metrics for {data}")

def main():
    print("=== Test 7: Monitoring & Stats Demo ===")
    
    # Enable debug mode for detailed logging
    pyhoox.enable_debug()
    
    print("\n--- Registering hooks with debug enabled ---")
    pyhoox.use("data_processing", slow_processor)
    pyhoox.use("data_processing", fast_processor)
    pyhoox.use("data_processing", error_prone_processor)
    pyhoox.use("metrics", metrics_collector)
    
    print("\n--- Triggering hooks multiple times ---")
    
    # Successful executions
    for i in range(3):
        print(f"\nExecution {i+1}:")
        pyhoox.trigger("data_processing", f"data_{i}")
        pyhoox.trigger("metrics", f"metric_{i}")
    
    # Test error handling
    print("\n--- Testing error handling ---")
    try:
        pyhoox.trigger("data_processing", "error")
    except Exception as e:
        print(f"[ERROR CAUGHT] {e}")
    
    # Show statistics
    print("\n=== STATISTICS ===")
    pyhoox.print_stats()
    
    # Get specific stats programmatically
    instance = pyhoox.get_global_instance()
    stats = instance.get_stats("data_processing")
    print(f"\nSpecific stats for 'data_processing': {stats}")
    
    # Show execution history
    print("\n--- Recent Execution History ---")
    history = instance.get_execution_history(limit=5)
    for i, execution in enumerate(history[-3:], 1):
        print(f"{i}. Hook: {execution.hook_name}, Status: {execution.status.value}, "
              f"Time: {execution.execution_time:.4f}s")
    
    print(f"\nTotal hooks in system: {instance.get_hook_count()}")
    print(f"Hooks for 'data_processing': {instance.get_hook_count('data_processing')}")

if __name__ == "__main__":
    main()
