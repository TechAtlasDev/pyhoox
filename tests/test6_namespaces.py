import pyhook

def database_logger(action, data):
    print(f"[DATABASE] {action}: {data}")

def cache_handler(action, data):
    print(f"[CACHE] {action}: {data}")

def analytics_tracker(action, data):
    print(f"[ANALYTICS] Tracking {action}: {data}")

def auth_logger(user, action):
    print(f"[AUTH] User {user} performed {action}")

def admin_logger(user, action):
    print(f"[ADMIN] Admin action: {user} -> {action}")

def main():
    print("=== Test 6: Namespaces & Contexts Demo ===")
    
    # Global hooks
    pyhook.use("global_event", lambda x: print(f"[GLOBAL] {x}"))
    
    print("\n--- Database Context ---")
    with pyhook.namespace("database"):
        # These hooks only exist within this namespace
        pyhook.use("create", database_logger)
        pyhook.use("update", database_logger) 
        pyhook.use("delete", database_logger)
        
        # Trigger within namespace
        pyhook.trigger("create", "user_table", {"name": "Alice", "age": 25})
        pyhook.trigger("update", "user_table", {"id": 1, "age": 26})
        pyhook.trigger("delete", "user_table", {"id": 1})
    
    print("\n--- Cache Context ---")
    with pyhook.namespace("cache"):
        pyhook.use("set", cache_handler)
        pyhook.use("get", cache_handler)
        pyhook.use("invalidate", cache_handler)
        
        pyhook.trigger("set", "user:123", {"name": "Bob", "role": "admin"})
        pyhook.trigger("get", "user:123")
        pyhook.trigger("invalidate", "user:*")
    
    print("\n--- Analytics Context ---")
    with pyhook.namespace("analytics"):
        pyhook.use("page_view", analytics_tracker)
        pyhook.use("click", analytics_tracker)
        pyhook.use("conversion", analytics_tracker)
        
        pyhook.trigger("page_view", "/dashboard", {"user_id": 123})
        pyhook.trigger("click", "signup_button", {"page": "/home"})
        pyhook.trigger("conversion", "signup", {"source": "google"}) 
    
    print("\n--- Nested Contexts ---")
    with pyhook.namespace("auth"):
        pyhook.use("login", auth_logger)
        pyhook.use("logout", auth_logger)
        
        # Nested admin context
        with pyhook.namespace("admin"):
            pyhook.use("login", admin_logger)  # Overrides auth login in this context
            pyhook.use("user_management", admin_logger)
            
            pyhook.trigger("login", "admin_user", "admin_login")
            pyhook.trigger("user_management", "admin_user", "delete_user")
        
        # Back to auth context
        pyhook.trigger("login", "regular_user", "normal_login")
        pyhook.trigger("logout", "regular_user", "logout")
    
    print("\n--- Global Event (should still work) ---")
    pyhook.trigger("global_event", "This works everywhere!")
    
    # Show hook statistics
    print("\n--- Hook Statistics ---")
    instance = pyhook.get_global_instance()
    print(f"Total hooks registered: {instance.get_hook_count()}")

if __name__ == "__main__":
    main()
