from pyhook import hook, trigger

@hook("before_pipeline_start")
def log_stage(*args, **kwargs):
    print(f"[HOOK] Antes de iniciar el pipeline de risks")

def main():
    print("=== Test 11: Spanish Hooks Demo ===")
    print("\n--- Probando el decorador @hook ---")
    trigger("before_pipeline_start", "iniciando...")
    print("\n--- Probando el método trigger ---")