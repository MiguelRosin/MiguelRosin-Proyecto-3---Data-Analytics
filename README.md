# PROYECTO LÓGICA: Katas de Python

Repositorio de ejercicios de programación en Python desarrollados como parte del Máster. El objetivo es demostrar el dominio de los fundamentos del lenguaje a través de 40 katas progresivas.

---

## Estructura del repositorio

```
📁 proyecto-katas-python/
├── katas_python.py   # Archivo principal con todos los ejercicios resueltos
└── README.md         # Este archivo
```

---

## Pasos seguidos durante el proyecto

### 1. Análisis del enunciado
Se leyó y clasificó cada kata según la competencia principal que evalúa:
- Funciones de orden superior (`map`, `filter`, `reduce`)
- Funciones `lambda`
- Manejo de excepciones (estándar y personalizadas)
- Programación orientada a objetos (clases)
- Estructuras de datos (listas, diccionarios, tuplas, sets)
- Condicionales e iteración

### 2. Organización del archivo
Cada kata sigue esta estructura interna para facilitar la lectura:

```python
# ──────────────────────────────────────────────
# KATA N
# <enunciado completo copiado del PDF>
# ──────────────────────────────────────────────
def nombre_funcion(parametros) -> tipo_retorno:
    """Docstring descriptivo."""
    ...
```

### 3. Implementación por bloques temáticos

**Katas 1–7 · Fundamentos y `map()`**
Primeras aproximaciones a funciones, diccionarios por comprensión, recursividad y transformación de listas con `map()`.

**Katas 8, 10, 11, 31 · Manejo de excepciones**
Se practica `try/except` con excepciones estándar (`ValueError`, `ZeroDivisionError`) y se crea una excepción personalizada `ListaVaciaError` (kata 10).

**Katas 9, 14, 16, 18–20 · `filter()`**
Filtrado de listas con criterios variados: mascotas prohibidas, palabras por inicial, longitud, calificaciones y tipos de dato.

**Katas 15, 19, 21, 26, 33 · Funciones `lambda`**
Las lambdas se asignan directamente a variables cuando el enunciado lo pide explícitamente, siguiendo las convenciones del lenguaje.

**Katas 17, 22–24 · `reduce()`**
Se importa `reduce` desde el módulo `functools` para acumulaciones: producto, diferencia total, concatenación de palabras y conversión de dígitos a número.

**Katas 34 y 36 · Programación orientada a objetos**
- `Arbol`: clase con atributos de instancia y cinco métodos que manipulan la estructura interna.
- `UsuarioBanco`: clase con validaciones de negocio, lanzamiento de errores y operaciones entre instancias.

**Kata 37 · Funciones de orden superior personalizadas**
`procesar_texto` recibe otra función como referencia indirecta (a través de un diccionario de opciones) y la llama con `*args`, demostrando el concepto de funciones de primera clase.

**Katas 38–41 · Condicionales y entrada de usuario**
Programas interactivos con `if/elif/else` para clasificar horas del día, calificaciones, áreas geométricas y precios con descuento.

### 4. Buenas prácticas aplicadas
- **Type hints** en todas las funciones (`str`, `list`, `int | float`, `tuple`...).
- **Docstrings** en cada función y clase.
- **Nombres descriptivos** en español para alinearse con el dominio del enunciado.
- **Separación de responsabilidades**: cada función hace una sola cosa.
- **Bloque `if __name__ == "__main__"`** para los casos de uso, evitando ejecución al importar.
- **Módulos estándar**: se usan `functools.reduce` y `math` en lugar de reimplementar funcionalidad ya existente.

### 5. Verificación
Cada kata fue ejecutada manualmente para comprobar que el resultado es correcto antes de considerarla terminada. El bloque de demostración al final del archivo cubre todos los ejercicios no interactivos.

---

## Competencias demostradas

| Competencia | Katas |
|---|---|
| Tipos de datos básicos y funciones incorporadas | 1, 25, 29, 30 |
| Estructuras de datos y sus métodos | 1, 3, 13, 28 |
| Condicionales | 5, 38, 39, 40, 41 |
| Estructuras de iteración | 28, 31, 32 |
| Funciones (parámetros, lambdas, recursividad, orden superior) | 2–7, 12–27, 33, 37 |
| Clases y POO | 34, 36 |
| Módulos (`functools`, `math`) | 17, 22–24, 40 |
| Manejo de excepciones | 8, 10, 11, 31, 34, 36 |

---

## Cómo ejecutar

Requiere **Python 3.10+** (se usa la sintaxis `int | float` para type hints).

```bash
python katas_python.py
```

Las katas interactivas (8, 11, 31, 41) solicitan entrada por teclado y no se ejecutan en el bloque de demostración automática; pueden invocarse directamente desde un intérprete:

```python
from katas_python import division_segura, pedir_edad, compra_con_descuento
division_segura()
```
