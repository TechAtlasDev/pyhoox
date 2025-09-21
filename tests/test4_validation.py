import pyhook
from pyhook.features.validation import SchemaValidator, TypeValidator, RangeValidator

def process_user_data(user):
    print(f"[PROCESSING] User: {user['name']}, Age: {user['age']}")

def process_numbers(num):
    print(f"[MATH] Processing number: {num}")

def log_strings(text):
    print(f"[STRING] Logged: '{text}'")

def main():
    print("=== Test 4: Validation & Filtering Demo ===")
    
    # Schema validation for complex data
    user_schema = {
        "type": "object",
        "required": ["name", "age"],
        "properties": {
            "name": {"type": "string", "minLength": 2},
            "age": {"type": "integer", "minimum": 0, "maximum": 120}
        }
    }
    
    # Type validation
    pyhook.use("user_signup", process_user_data, validator=user_schema)
    pyhook.use("number_processing", process_numbers, validator=int)
    pyhook.use("text_processing", log_strings, validator=str)
    
    # Filter that doubles numbers
    pyhook.use("number_processing", process_numbers, 
               filter=lambda x: x * 2, 
               validator=lambda x: x > 0)
    
    print("\n--- Valid Data Tests ---")
    
    # Valid user data
    valid_user = {"name": "Alice", "age": 25}
    pyhook.trigger("user_signup", valid_user)
    
    # Valid number
    pyhook.trigger("number_processing", 5)
    
    # Valid string  
    pyhook.trigger("text_processing", "Hello PyHook!")
    
    print("\n--- Invalid Data Tests (should be filtered/fail) ---")
    
    try:
        # Invalid user (missing required field)
        invalid_user = {"name": "Bob"}  # Missing age
        pyhook.trigger("user_signup", invalid_user)
    except Exception as e:
        print(f"[ERROR] User validation failed: {e}")
    
    try:
        # Invalid number (wrong type)
        pyhook.trigger("number_processing", "not_a_number")
    except Exception as e:
        print(f"[ERROR] Number validation failed: {e}")
    
    try:
        # Invalid string (wrong type)
        pyhook.trigger("text_processing", 123)
    except Exception as e:
        print(f"[ERROR] String validation failed: {e}")

if __name__ == "__main__":
    main()
