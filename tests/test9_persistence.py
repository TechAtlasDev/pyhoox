import pyhook
from pyhook.features.persistence import JsonPersistenceBackend, MemoryPersistenceBackend

def persistent_logger(data):
    print(f"[PERSISTENT] Logged: {data}")

def session_handler(data):
    print(f"[SESSION] Handling: {data}")

def cleanup_handler():
    print("[CLEANUP] Application cleanup")

def main():
    print("=== Test 9: Persistence & Lifecycle Demo ===")
    
    # Get PyHook instance
    instance = pyhook.get_global_instance()
    
    print("\n--- Setting up persistence ---")
    # Use JSON backend for human-readable storage
    json_backend = JsonPersistenceBackend("./test_hooks.json")
    instance.enable_persistence(json_backend, auto_save=True, interval=30.0)
    
    print("\n--- Registering hooks for persistence test ---")
    pyhook.use("app_start", persistent_logger)
    pyhook.use("app_start", session_handler)
    pyhook.use("app_shutdown", cleanup_handler)
    
    # Add some tagged hooks for organization
    pyhook.use("user_action", lambda action: print(f"[USER] {action}"), tags=["ui", "tracking"])
    pyhook.use("system_event", lambda event: print(f"[SYSTEM] {event}"), tags=["internal", "monitoring"])
    
    print("\n--- Triggering events ---")
    pyhook.trigger("app_start", "Application starting up...")
    pyhook.trigger("user_action", "Button clicked")
    pyhook.trigger("system_event", "Memory usage: 45%")
    
    print("\n--- Manually saving hooks ---")
    instance.save_hooks()
    print("Hooks saved to persistence backend!")
    
    print("\n--- Hook listing and management ---")
    all_hooks = pyhook.list_hooks()
    for hook_name, hook_list in all_hooks.items():
        print(f"Hook '{hook_name}': {len(hook_list)} callbacks")
        for hook in hook_list:
            if hook.tags:
                print(f"  - {hook.callback.__name__} (tags: {hook.tags})")
            else:
                print(f"  - {hook.callback.__name__}")
    
    print("\n--- Testing hook removal ---")
    print(f"Hooks before removal: {instance.get_hook_count()}")
    
    pyhook.remove("user_action")  # Remove all callbacks for this hook
    print(f"Hooks after removing 'user_action': {instance.get_hook_count()}")
    
    print("\n--- Testing clear functionality ---")
    # Add a temporary hook
    pyhook.use("temp_event", lambda: print("Temporary"))
    print(f"Hooks with temp: {instance.get_hook_count()}")
    
    # Clear specific hook
    pyhook.clear_hooks("temp_event")
    print(f"Hooks after clearing temp: {instance.get_hook_count()}")
    
    print("\n--- Final app shutdown ---")
    pyhook.trigger("app_shutdown")
    
    print("\n--- Final persistence save ---")
    instance.save_hooks()
    
    print(f"\nFinal hook count: {instance.get_hook_count()}")
    print("Check './test_hooks.json' for persisted hook metadata!")

if __name__ == "__main__":
    main()
