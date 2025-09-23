import asyncio
import pyhoox

async def async_data_processor(data):
    print(f"[ASYNC] Processing {data['type']} data...")
    await asyncio.sleep(0.1)
    return f"processed_{data['type']}"

def sync_notifier(data):
    print(f"[SYNC] Notification sent for: {data}")

async def debug_async():
    print("=== Debug Test 3 ===")
    
    # Registramos los hooks
    pyhoox.use("test_hook", async_data_processor)
    pyhoox.use("test_hook", sync_notifier)
    
    # Verificamos qué hooks se registraron
    instance = pyhoox.get_global_instance()
    print(f"Sync hooks: {list(instance._sync_registry._hooks.keys())}")
    print(f"Async hooks: {list(instance._async_registry._hooks.keys())}")
    
    if "test_hook" in instance._sync_registry._hooks:
        print(f"Sync hooks for 'test_hook': {len(instance._sync_registry._hooks['test_hook'])}")
    
    if "test_hook" in instance._async_registry._hooks:
        print(f"Async hooks for 'test_hook': {len(instance._async_registry._hooks['test_hook'])}")
    
    # Ejecutamos
    data = {"type": "user_data", "id": 456}
    results = await pyhoox.async_trigger("test_hook", data)
    print(f"Results: {results}")

def main():
    print("=== Debug Test Async Hooks ===")
    asyncio.run(debug_async())

if __name__ == "__main__":
    main()
