"""
Módulo validaciones.py
Contiene funciones para validar datos comunes.

Autora: Sara
"""

import re

def puede_votar(edad: int) -> bool:
    """
    Verifica si una persona puede votar según su edad.

    Args:
        edad (int): Edad de la persona.

    Returns:
        bool: True si la edad es mayor o igual a 18, False en caso contrario.

    Ejemplo:
        >>> puede_votar(20)
        True
        >>> puede_votar(16)
        False
    """
    return edad >= 18

def es_palindromo(texto: str) -> bool:
    """
    Verifica si un texto es palíndromo.

    Ignora espacios, mayúsculas/minúsculas y signos de puntuación.
    Por ejemplo, "Anita lava la tina" sí es palíndromo.

    Args:
        texto (str): Texto a verificar.

    Returns:
        bool: True si es palíndromo, False en caso contrario.

    Ejemplo:
        >>> es_palindromo("Anita lava la tina")
        True
        >>> es_palindromo("hola")
        False
    """
    limpio = ''.join(c.lower() for c in texto if c.isalnum())
    return limpio == limpio[::-1]

def es_email_valido(email: str) -> bool:
    """
    Verifica si un correo electrónico tiene un formato básico válido.

    El formato válido debe tener texto, un @, texto, un punto y texto.
    Por ejemplo: usuario@ejemplo.com

    Args:
        email (str): Correo electrónico a verificar.

    Returns:
        bool: True si el formato es válido, False en caso contrario.

    Ejemplo:
        >>> es_email_valido("sara@ejemplo.com")
        True
        >>> es_email_valido("saraejemplo.com")
        False
    """
    patron = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return re.match(patron, email) is not None