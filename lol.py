def sumar(a, b):
    """Suma dos números y retorna el resultado."""
    return a + b

def main():
    print("=== Calculadora Simple ===")
    print("Suma de dos números\n")
    
    try:
        num1 = float(input("Ingresa el primer número: "))
        num2 = float(input("Ingresa el segundo número: "))
        
        resultado = sumar(num1, num2)
        print(f"\n{num1} + {num2} = {resultado}")
    
    except ValueError:
        print("Error: Por favor ingresa números válidos.")

if __name__ == "__main__":
    main()