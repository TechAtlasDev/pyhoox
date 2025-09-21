from pyhoox import trigger

def main():
    print ("Bienvenido en la calculadora")
    print ("Sumando 2 + 2")
    trigger("on_start_calculator", [2, 2])
    print (f"Resultado: {4}")