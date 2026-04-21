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

    # Este código define una función `sumar` que toma dos números como argumentos y devuelve su suma. La función `main` se encarga de interactuar con el usuario, solicitando dos números, llamando a la función `sumar` y mostrando el resultado. Si el usuario ingresa un valor no numérico, se captura la excepción `ValueError` y se muestra un mensaje de error.
    #equisde