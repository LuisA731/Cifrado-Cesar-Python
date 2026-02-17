# Cifrador César - Español/Inglés

Este es un programa simple de cifrado y descifrado César que soporta dos alfabetos: español (con ñ) e inglés.

## Descripcion

El cifrado César es un tipo de cifrado por sustitución en el que cada letra del texto original es desplazada un número fijo de posiciones en el alfabeto. Este programa implementa esta técnica permitiendo al usuario elegir entre alfabeto español (incluye la letra 'ñ') o inglés.

## Caracteristicas

- Cifrado y descifrado de mensajes
- Soporte para dos alfabetos:
  - Español (27 letras: incluye 'ñ')
  - Inglés (26 letras)
- Manejo de mayúsculas y minúsculas - preserva el caso original de las letras
- Interfaz de menú interactiva fácil de usar
- Preserva caracteres especiales - espacios, números y signos de puntuación no se modifican

## Como usar

1. Ejecuta el programa
2. Selecciona una opción del menú principal:
   - 1) Cifrar - Para codificar un mensaje
   - 2) Descifrar - Para decodificar un mensaje
   - 3) Salir - Para terminar el programa

3. Si seleccionas cifrar o descifrar:
   - Elige el alfabeto (1 para Español, 2 para Inglés)
   - Ingresa el número de desplazamiento (ej: 3)
   - Escribe el texto que deseas procesar

4. Obtén tu resultado

## Ejemplo de uso

```
===== MENU PRINCIPAL =====
1) Cifrar
2) Descifrar
3) Salir
Seleccione una opcion: 1

--- CIFRAR ---
1) Español
2) Ingles

Seleccione abecedario: 1
Agregue desplazamiento: 3
Ingrese el texto a cifrar: Hola Mundo

Texto cifrado: Krñd Pxñgr
```

## Requisitos

- Python 3.x
- No requiere librerías externas

## Estructura del codigo

- `cifrar()` - Función que maneja el cifrado de textos
- `descifrar()` - Función que maneja el descifrado de textos
- `mostrar_menu()` - Muestra las opciones disponibles
- `menu_principal()` - Controla el flujo principal del programa
- `salir()` - Función para terminar el programa

## Como funciona

1. El programa detecta si cada letra es mayúscula o minúscula
2. Busca la letra en el alfabeto seleccionado (en minúscula)
3. Aplica el desplazamiento (suma para cifrar, resta para descifrar)
4. Usa módulo para mantener el resultado dentro del tamaño del alfabeto
5. Restaura el caso original de la letra (mayúscula/minúscula)
6. Los caracteres que no están en el alfabeto se mantienen sin cambios


## Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo LICENSE para más detalles.

## Autor

Luis Miguel Pérez Arroyo

