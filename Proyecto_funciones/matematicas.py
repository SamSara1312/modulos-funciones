"""
Módulo matematicas.py
Contiene funciones matemáticas básicas.

Autora: Sara
"""

import math

def area_circulo(radio: float) -> float:
    """
    Calcula el área de un círculo.

    Args:
        radio (float): Radio del círculo. Debe ser mayor o igual a 0.

    Returns:
        float: Área del círculo calculada como pi * radio^2.

    Ejemplo:
        >>> area_circulo(5)
        78.53981633974483
    """
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")
    return math.pi * radio ** 2

def perimetro_circulo(radio: float) -> float:
    """
    Calcula el perímetro (circunferencia) de un círculo.

    Args:
        radio (float): Radio del círculo. Debe ser mayor o igual a 0.

    Returns:
        float: Perímetro calculado como 2 * pi * radio.

    Ejemplo:
        >>> perimetro_circulo(5)
        31.41592653589793
    """
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")
    return 2 * math.pi * radio

def es_primo(n: int) -> bool:
    """
    Verifica si un número es primo.

    Un número primo es mayor que 1 y solo es divisible entre 1 y él mismo.

    Args:
        n (int): Número entero a verificar.

    Returns:
        bool: True si es primo, False en caso contrario.

    Ejemplo:
        >>> es_primo(7)
        True
        >>> es_primo(8)
        False
    """
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def factorial(n: int) -> int:
    """
    Calcula el factorial de un número entero no negativo.

    Args:
        n (int): Número entero. Debe ser mayor o igual a 0.

    Returns:
        int: Factorial de n. Por definición, factorial(0) = 1.

    Ejemplo:
        >>> factorial(5)
        120
    """
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos.")
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado