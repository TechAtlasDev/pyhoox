import pyhoox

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
    pyhoox.use("global_event", lambda x: print(f"[GLOBAL] {x}"))
    
    print("\n--- Database Context ---")
    with pyhoox.namespace("database"):
        # These hooks only exist within this namespace
        pyhoox.use("create", database_logger)
        pyhoox.use("update", database_logger) 
        pyhoox.use("delete", database_logger)
        
        # Trigger within namespace
        pyhoox.trigger("create", "user_table", {"name": "Alice", "age": 25})
        pyhoox.trigger("update", "user_table", {"id": 1, "age": 26})
        pyhoox.trigger("delete", "user_table", {"id": 1})
    
    print("\n--- Cache Context ---")
    with pyhoox.namespace("cache"):
        pyhoox.use("set", cache_handler)
        pyhoox.use("get", cache_handler)
        pyhoox.use("invalidate", cache_handler)
        
        pyhoox.trigger("set", "user:123", {"name": "Bob", "role": "admin"})
        pyhoox.trigger("get", "user:123")
        pyhoox.trigger("invalidate", "user:*")
    
    print("\n--- Analytics Context ---")
    with pyhoox.namespace("analytics"):
        pyhoox.use("page_view", analytics_tracker)
        pyhoox.use("click", analytics_tracker)
        pyhoox.use("conversion", analytics_tracker)
        
        pyhoox.trigger("page_view", "/dashboard", {"user_id": 123})
        pyhoox.trigger("click", "signup_button", {"page": "/home"})
        pyhoox.trigger("conversion", "signup", {"source": "google"}) 
    
    print("\n--- Nested Contexts ---")
    with pyhoox.namespace("auth"):
        pyhoox.use("login", auth_logger)
        pyhoox.use("logout", auth_logger)
        
        # Nested admin context
        with pyhoox.namespace("admin"):
            pyhoox.use("login", admin_logger)  # Overrides auth login in this context
            pyhoox.use("user_management", admin_logger)
            
            pyhoox.trigger("login", "admin_user", "admin_login")
            pyhoox.trigger("user_management", "admin_user", "delete_user")
        
        # Back to auth context
        pyhoox.trigger("login", "regular_user", "normal_login")
        pyhoox.trigger("logout", "regular_user", "logout")
    
    print("\n--- Global Event (should still work) ---")
    pyhoox.trigger("global_event", "This works everywhere!")
    
    # Show hook statistics
    print("\n--- Hook Statistics ---")
    instance = pyhoox.get_global_instance()
    print(f"Total hooks registered: {instance.get_hook_count()}")

if __name__ == "__main__":
    main()
