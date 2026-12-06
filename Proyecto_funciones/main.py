"""
Programa principal main.py
Utiliza los módulos matematicas y validaciones.

Autora: Sara
"""

import matematicas
import validaciones

def main():
    """Ejecuta ejemplos de todas las funciones de ambos módulos."""
    print("=== MÓDULO MATEMÁTICAS ===")
    print(f"Área de círculo (radio 5): {matematicas.area_circulo(5):.2f}")
    print(f"Perímetro de círculo (radio 5): {matematicas.perimetro_circulo(5):.2f}")
    print(f"¿7 es primo? {matematicas.es_primo(7)}")
    print(f"¿8 es primo? {matematicas.es_primo(8)}")
    print(f"Factorial de 5: {matematicas.factorial(5)}")

    print("\n=== MÓDULO VALIDACIONES ===")
    print(f"¿Puede votar con 20 años? {validaciones.puede_votar(20)}")
    print(f"¿Puede votar con 16 años? {validaciones.puede_votar(16)}")
    print(f"¿'Anita lava la tina' es palíndromo? {validaciones.es_palindromo('Anita lava la tina')}")
    print(f"¿'hola' es palíndromo? {validaciones.es_palindromo('hola')}")
    print(f"¿'sara@ejemplo.com' es email válido? {validaciones.es_email_valido('sara@ejemplo.com')}")
    print(f"¿'saraejemplo.com' es email válido? {validaciones.es_email_valido('saraejemplo.com')}")

if __name__ == "__main__":
    main()