import asyncio
import pyhoox

async def async_data_processor(data):
    print(f"[ASYNC] Processing {data['type']} data...")
    await asyncio.sleep(0.1)  # Simulate async work
    print(f"[ASYNC] Finished processing {data['type']}")
    return f"processed_{data['type']}"

async def async_validator(data):
    print(f"[ASYNC VALIDATOR] Validating {data}")
    await asyncio.sleep(0.05)
    return data.get('valid', True)

async def async_logger(data):
    print(f"[ASYNC LOGGER] Logged: {data}")

def sync_notifier(data):
    print(f"[SYNC] Notification sent for: {data}")

async def initialize():
    print("=== Test 3: Async Hooks Demo ===")

    # Register async hooks
    pyhoox.use("async_processing", async_data_processor)
    pyhoox.use("async_processing", async_validator) 
    pyhoox.use("async_processing", async_logger)
    
    # Mix with sync hook
    pyhoox.use("async_processing", sync_notifier)
    
    data = {"type": "user_data", "id": 456, "valid": True}
    
    print("\nTriggering async hooks:")
    results = await pyhoox.async_trigger("async_processing", data)
    
    print(f"\nAsync execution results: {results}")
    
    # Test trigger_with_return
    print("\nTesting trigger_with_return:")
    filtered_results = await pyhoox.async_trigger_with_return("async_processing", data)
    print(f"Filtered results (non-None): {filtered_results}")

def main():
    asyncio.run(initialize())

if __name__ == "__main__":
    main()
