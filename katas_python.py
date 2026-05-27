"""
PROYECTO LÓGICA: Katas de Python
Soluciones completas con buenas prácticas, uso de map/filter/reduce,
clases, manejo de excepciones y programación orientada a objetos.
"""

from functools import reduce
import math


# ─────────────────────────────────────────────────────────────────────────────
# KATA 1
# Escribe una función que reciba una cadena de texto como parámetro y devuelva
# un diccionario con las frecuencias de cada letra en la cadena.
# Los espacios no deben ser considerados.
# ─────────────────────────────────────────────────────────────────────────────
def frecuencia_letras(cadena: str) -> dict:
    """Devuelve un diccionario con la frecuencia de cada letra (sin espacios)."""
    cadena = cadena.replace(" ", "").lower()
    return {letra: cadena.count(letra) for letra in set(cadena)}


# ─────────────────────────────────────────────────────────────────────────────
# KATA 2
# Dada una lista de números, obtén una nueva lista con el doble de cada valor.
# Usa la función map()
# ─────────────────────────────────────────────────────────────────────────────
def doblar_valores(numeros: list) -> list:
    """Devuelve una nueva lista con el doble de cada valor usando map()."""
    return list(map(lambda x: x * 2, numeros))


# ─────────────────────────────────────────────────────────────────────────────
# KATA 3
# Escribe una función que tome una lista de palabras y una palabra objetivo
# como parámetros. La función debe devolver una lista con todas las palabras
# de la lista original que contengan la palabra objetivo.
# ─────────────────────────────────────────────────────────────────────────────
def palabras_que_contienen(palabras: list, objetivo: str) -> list:
    """Devuelve las palabras de la lista que contienen la palabra objetivo."""
    return [palabra for palabra in palabras if objetivo in palabra]


# ─────────────────────────────────────────────────────────────────────────────
# KATA 4
# Genera una función que calcule la diferencia entre los valores de dos listas.
# Usa la función map()
# ─────────────────────────────────────────────────────────────────────────────
def diferencia_listas(lista1: list, lista2: list) -> list:
    """Calcula la diferencia elemento a elemento entre dos listas usando map()."""
    return list(map(lambda a, b: a - b, lista1, lista2))


# ─────────────────────────────────────────────────────────────────────────────
# KATA 5
# Escribe una función que tome una lista de números como parámetro y un valor
# opcional nota_aprobado (por defecto 5). La función debe calcular la media de
# los números en la lista y determinar si la media es mayor o igual que
# nota_aprobado. Si es así, el estado será "aprobado", de lo contrario,
# "suspenso". La función debe devolver una tupla con la media y el estado.
# ─────────────────────────────────────────────────────────────────────────────
def media_y_estado(numeros: list, nota_aprobado: float = 5.0) -> tuple:
    """Calcula la media y determina si está aprobado o suspenso."""
    media = sum(numeros) / len(numeros)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return (media, estado)


# ─────────────────────────────────────────────────────────────────────────────
# KATA 6
# Escribe una función que calcule el factorial de un número de manera recursiva.
# ─────────────────────────────────────────────────────────────────────────────
def factorial(n: int) -> int:
    """Calcula el factorial de n de manera recursiva."""
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos.")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# ─────────────────────────────────────────────────────────────────────────────
# KATA 7
# Genera una función que convierta una lista de tuplas a una lista de strings.
# Usa la función map()
# ─────────────────────────────────────────────────────────────────────────────
def tuplas_a_strings(tuplas: list) -> list:
    """Convierte una lista de tuplas a una lista de strings usando map()."""
    return list(map(str, tuplas))


# ─────────────────────────────────────────────────────────────────────────────
# KATA 8
# Escribe un programa que pida al usuario dos números e intente dividirlos.
# Si el usuario ingresa un valor no numérico o intenta dividir por cero,
# maneja esas excepciones de manera adecuada. Asegúrate de mostrar un mensaje
# indicando si la división fue exitosa o no.
# ─────────────────────────────────────────────────────────────────────────────
def division_segura():
    """Pide dos números al usuario e intenta dividirlos, manejando excepciones."""
    try:
        a = float(input("Introduce el primer número: "))
        b = float(input("Introduce el segundo número: "))
        resultado = a / b
        print(f"División exitosa: {a} / {b} = {resultado}")
    except ValueError:
        print("Error: debes introducir valores numéricos.")
    except ZeroDivisionError:
        print("Error: no se puede dividir entre cero.")


# ─────────────────────────────────────────────────────────────────────────────
# KATA 9
# Escribe una función que tome una lista de nombres de mascotas como parámetro
# y devuelva una nueva lista excluyendo ciertas mascotas prohibidas en España.
# La lista de mascotas a excluir es ["Mapache", "Tigre", "Serpiente Pitón",
# "Cocodrilo", "Oso"]. Usa la función filter()
# ─────────────────────────────────────────────────────────────────────────────
def filtrar_mascotas(mascotas: list) -> list:
    """Devuelve la lista de mascotas excluyendo las prohibidas en España."""
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    return list(filter(lambda mascota: mascota not in prohibidas, mascotas))


# ─────────────────────────────────────────────────────────────────────────────
# KATA 10
# Escribe una función que reciba una lista de números y calcule su promedio.
# Si la lista está vacía, lanza una excepción personalizada y maneja el error
# adecuadamente.
# ─────────────────────────────────────────────────────────────────────────────
class ListaVaciaError(Exception):
    """Excepción personalizada para listas vacías."""
    pass


def promedio_con_excepcion(numeros: list) -> float:
    """Calcula el promedio de una lista; lanza ListaVaciaError si está vacía."""
    if not numeros:
        raise ListaVaciaError("La lista está vacía, no se puede calcular el promedio.")
    return sum(numeros) / len(numeros)


# ─────────────────────────────────────────────────────────────────────────────
# KATA 11
# Escribe un programa que pida al usuario que introduzca su edad. Si el usuario
# ingresa un valor no numérico o un valor fuera del rango esperado (menor que 0
# o mayor que 120), maneja las excepciones adecuadamente.
# ─────────────────────────────────────────────────────────────────────────────
def pedir_edad():
    """Pide la edad al usuario y maneja valores no numéricos o fuera de rango."""
    try:
        edad = int(input("Introduce tu edad: "))
        if edad < 0 or edad > 120:
            raise ValueError("Edad fuera del rango válido (0-120).")
        print(f"Edad registrada: {edad}")
    except ValueError as e:
        print(f"Error: {e}")


# ─────────────────────────────────────────────────────────────────────────────
# KATA 12
# Genera una función que al recibir una frase devuelva una lista con la
# longitud de cada palabra. Usa la función map()
# ─────────────────────────────────────────────────────────────────────────────
def longitud_palabras(frase: str) -> list:
    """Devuelve una lista con la longitud de cada palabra de la frase."""
    return list(map(len, frase.split()))


# ─────────────────────────────────────────────────────────────────────────────
# KATA 13
# Genera una función la cual, para un conjunto de caracteres, devuelva una
# lista de tuplas con cada letra en mayúsculas y minúsculas. Las letras no
# pueden estar repetidas. Usa la función map()
# ─────────────────────────────────────────────────────────────────────────────
def mayusculas_minusculas(caracteres: str) -> list:
    """Devuelve lista de tuplas (mayúscula, minúscula) sin letras repetidas."""
    sin_repetir = list(dict.fromkeys(caracteres))
    return list(map(lambda c: (c.upper(), c.lower()), sin_repetir))


# ─────────────────────────────────────────────────────────────────────────────
# KATA 14
# Crea una función que retorne las palabras de una lista de palabras que
# comiencen con una letra en específico. Usa la función filter()
# ─────────────────────────────────────────────────────────────────────────────
def palabras_por_letra(palabras: list, letra: str) -> list:
    """Devuelve las palabras que comienzan con la letra indicada."""
    return list(filter(lambda p: p.lower().startswith(letra.lower()), palabras))


# ─────────────────────────────────────────────────────────────────────────────
# KATA 15
# Crea una función lambda que sume 3 a cada número de una lista dada.
# ─────────────────────────────────────────────────────────────────────────────
sumar_tres = lambda numeros: list(map(lambda x: x + 3, numeros))


# ─────────────────────────────────────────────────────────────────────────────
# KATA 16
# Escribe una función que tome una cadena de texto y un número entero n como
# parámetros y devuelva una lista de todas las palabras que sean más largas
# que n. Usa la función filter()
# ─────────────────────────────────────────────────────────────────────────────
def palabras_mas_largas(cadena: str, n: int) -> list:
    """Devuelve las palabras de la cadena que tengan más de n caracteres."""
    return list(filter(lambda p: len(p) > n, cadena.split()))


# ─────────────────────────────────────────────────────────────────────────────
# KATA 17
# Crea una función que tome una lista de dígitos y devuelva el número
# correspondiente. Por ejemplo, [5,7,2] corresponde al número 572.
# Usa la función reduce()
# ─────────────────────────────────────────────────────────────────────────────
def digitos_a_numero(digitos: list) -> int:
    """Convierte una lista de dígitos al número correspondiente usando reduce()."""
    return reduce(lambda acc, d: acc * 10 + d, digitos)


# ─────────────────────────────────────────────────────────────────────────────
# KATA 18
# Escribe un programa en Python que cree una lista de diccionarios que contenga
# información de estudiantes (nombre, edad, calificación) y use la función
# filter para extraer a los estudiantes con una calificación mayor o igual a 90.
# Usa la función filter()
# ─────────────────────────────────────────────────────────────────────────────
def estudiantes_sobresalientes(estudiantes: list) -> list:
    """Filtra los estudiantes con calificación mayor o igual a 90."""
    return list(filter(lambda e: e["calificacion"] >= 90, estudiantes))


# ─────────────────────────────────────────────────────────────────────────────
# KATA 19
# Crea una función lambda que filtre los números impares de una lista dada.
# ─────────────────────────────────────────────────────────────────────────────
filtrar_impares = lambda numeros: list(filter(lambda x: x % 2 != 0, numeros))


# ─────────────────────────────────────────────────────────────────────────────
# KATA 20
# Para una lista con elementos tipo integer y string obtén una nueva lista
# sólo con los valores int. Usa la función filter()
# ─────────────────────────────────────────────────────────────────────────────
def solo_enteros(lista: list) -> list:
    """Devuelve solo los elementos de tipo int de una lista mixta."""
    return list(filter(lambda x: isinstance(x, int) and not isinstance(x, bool), lista))


# ─────────────────────────────────────────────────────────────────────────────
# KATA 21
# Crea una función que calcule el cubo de un número dado mediante una función lambda.
# ─────────────────────────────────────────────────────────────────────────────
cubo = lambda n: n ** 3


# ─────────────────────────────────────────────────────────────────────────────
# KATA 22
# Dada una lista numérica, obtén el producto total de los valores de dicha lista.
# Usa la función reduce()
# ─────────────────────────────────────────────────────────────────────────────
def producto_total(numeros: list) -> int | float:
    """Calcula el producto de todos los valores de la lista usando reduce()."""
    return reduce(lambda a, b: a * b, numeros)


# ─────────────────────────────────────────────────────────────────────────────
# KATA 23
# Concatena una lista de palabras. Usa la función reduce()
# ─────────────────────────────────────────────────────────────────────────────
def concatenar_palabras(palabras: list) -> str:
    """Concatena una lista de palabras en una sola cadena usando reduce()."""
    return reduce(lambda a, b: a + " " + b, palabras)


# ─────────────────────────────────────────────────────────────────────────────
# KATA 24
# Calcula la diferencia total en los valores de una lista. Usa la función reduce()
# ─────────────────────────────────────────────────────────────────────────────
def diferencia_total(numeros: list) -> int | float:
    """Calcula la diferencia acumulada de los valores de la lista usando reduce()."""
    return reduce(lambda a, b: a - b, numeros)


# ─────────────────────────────────────────────────────────────────────────────
# KATA 25
# Crea una función que cuente el número de caracteres en una cadena de texto dada.
# ─────────────────────────────────────────────────────────────────────────────
def contar_caracteres(cadena: str) -> int:
    """Cuenta el número de caracteres en una cadena de texto."""
    return len(cadena)


# ─────────────────────────────────────────────────────────────────────────────
# KATA 26
# Crea una función lambda que calcule el resto de la división entre dos números.
# ─────────────────────────────────────────────────────────────────────────────
resto_division = lambda a, b: a % b


# ─────────────────────────────────────────────────────────────────────────────
# KATA 27
# Crea una función que calcule el promedio de una lista de números.
# ─────────────────────────────────────────────────────────────────────────────
def promedio(numeros: list) -> float:
    """Calcula el promedio de una lista de números."""
    return sum(numeros) / len(numeros)


# ─────────────────────────────────────────────────────────────────────────────
# KATA 28
# Crea una función que busque y devuelva el primer elemento duplicado en una
# lista dada.
# ─────────────────────────────────────────────────────────────────────────────
def primer_duplicado(lista: list):
    """Busca y devuelve el primer elemento duplicado de la lista."""
    vistos = set()
    for elemento in lista:
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    return None


# ─────────────────────────────────────────────────────────────────────────────
# KATA 29
# Crea una función que convierta una variable en una cadena de texto y
# enmascare todos los caracteres con el carácter '#', excepto los últimos cuatro.
# ─────────────────────────────────────────────────────────────────────────────
def enmascarar(variable) -> str:
    """Convierte la variable a string y enmascara todos los caracteres salvo los últimos 4."""
    texto = str(variable)
    if len(texto) <= 4:
        return texto
    return "#" * (len(texto) - 4) + texto[-4:]


# ─────────────────────────────────────────────────────────────────────────────
# KATA 30
# Crea una función que determine si dos palabras son anagramas, es decir,
# si están formadas por las mismas letras pero en diferente orden.
# ─────────────────────────────────────────────────────────────────────────────
def son_anagramas(palabra1: str, palabra2: str) -> bool:
    """Determina si dos palabras son anagramas entre sí."""
    return sorted(palabra1.lower()) == sorted(palabra2.lower())


# ─────────────────────────────────────────────────────────────────────────────
# KATA 31
# Crea una función que solicite al usuario ingresar una lista de nombres y
# luego solicite un nombre para buscar en esa lista. Si el nombre está en la
# lista, se imprime un mensaje indicando que fue encontrado; de lo contrario,
# se lanza una excepción.
# ─────────────────────────────────────────────────────────────────────────────
def buscar_nombre_en_lista():
    """Pide una lista de nombres y busca uno; lanza excepción si no se encuentra."""
    nombres = input("Introduce una lista de nombres separados por comas: ").split(",")
    nombres = [n.strip() for n in nombres]
    buscar = input("Introduce el nombre a buscar: ").strip()
    if buscar in nombres:
        print(f"'{buscar}' fue encontrado en la lista.")
    else:
        raise ValueError(f"'{buscar}' no está en la lista.")


# ─────────────────────────────────────────────────────────────────────────────
# KATA 32
# Crea una función que tome un nombre completo y una lista de empleados, busque
# el nombre completo en la lista y devuelva el puesto del empleado si está en
# la lista; de lo contrario, devuelve un mensaje indicando que la persona no
# trabaja aquí.
# ─────────────────────────────────────────────────────────────────────────────
def buscar_empleado(nombre_completo: str, empleados: list) -> str:
    """Busca el puesto de un empleado por nombre completo."""
    for empleado in empleados:
        if empleado["nombre"] == nombre_completo:
            return empleado["puesto"]
    return f"'{nombre_completo}' no trabaja aquí."


# ─────────────────────────────────────────────────────────────────────────────
# KATA 33
# Crea una función lambda que sume elementos correspondientes de dos listas dadas.
# ─────────────────────────────────────────────────────────────────────────────
sumar_listas = lambda l1, l2: list(map(lambda a, b: a + b, l1, l2))


# ─────────────────────────────────────────────────────────────────────────────
# KATA 34
# Crea la clase Arbol, define un árbol genérico con un tronco y ramas como
# atributos. Los métodos disponibles son: crecer_tronco, nueva_rama,
# crecer_ramas, quitar_rama e info_arbol.
#
# Caso de uso:
#   1. Crear un árbol.
#   2. Hacer crecer el tronco del árbol una unidad.
#   3. Añadir una nueva rama al árbol.
#   4. Hacer crecer todas las ramas del árbol una unidad.
#   5. Añadir dos nuevas ramas al árbol.
#   6. Retirar la rama situada en la posición 2.
#   7. Obtener información sobre el árbol.
# ─────────────────────────────────────────────────────────────────────────────
class Arbol:
    """Representa un árbol genérico con tronco y ramas."""

    def __init__(self):
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self):
        """Aumenta la longitud del tronco en una unidad."""
        self.tronco += 1

    def nueva_rama(self):
        """Agrega una nueva rama de longitud 1."""
        self.ramas.append(1)

    def crecer_ramas(self):
        """Aumenta en una unidad la longitud de todas las ramas."""
        self.ramas = [rama + 1 for rama in self.ramas]

    def quitar_rama(self, posicion: int):
        """Elimina la rama en la posición indicada."""
        if 0 <= posicion < len(self.ramas):
            self.ramas.pop(posicion)
        else:
            raise IndexError(f"Posición {posicion} fuera de rango.")

    def info_arbol(self) -> dict:
        """Devuelve información sobre el árbol."""
        return {
            "longitud_tronco": self.tronco,
            "numero_ramas": len(self.ramas),
            "longitudes_ramas": self.ramas,
        }


# ─────────────────────────────────────────────────────────────────────────────
# KATA 36
# Crea la clase UsuarioBanco, que representa a un usuario de un banco con su
# nombre, saldo y si tiene o no cuenta corriente. Proporciona métodos para:
# retirar dinero, transferir dinero desde otro usuario y agregar dinero al saldo.
#
# Caso de uso:
#   1. Crear dos usuarios: "Alicia" con saldo 100 y "Bob" con saldo 50,
#      ambos con cuenta corriente.
#   2. Agregar 20 unidades de saldo a "Bob".
#   3. Hacer una transferencia de 70 unidades desde "Bob" a "Alicia".
#   4. Retirar 50 unidades de saldo a "Alicia".
# ─────────────────────────────────────────────────────────────────────────────
class UsuarioBanco:
    """Representa a un usuario de un banco con nombre, saldo y cuenta corriente."""

    def __init__(self, nombre: str, saldo: float, cuenta_corriente: bool):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad: float):
        """Retira dinero del saldo del usuario."""
        if not self.cuenta_corriente:
            raise PermissionError(f"{self.nombre} no tiene cuenta corriente.")
        if cantidad > self.saldo:
            raise ValueError(f"Saldo insuficiente. Saldo actual: {self.saldo}")
        self.saldo -= cantidad
        print(f"{self.nombre} retiró {cantidad}€. Saldo actual: {self.saldo}€")

    def transferir_dinero(self, origen: "UsuarioBanco", cantidad: float):
        """Recibe una transferencia desde otro usuario."""
        if not origen.cuenta_corriente:
            raise PermissionError(f"{origen.nombre} no tiene cuenta corriente.")
        if cantidad > origen.saldo:
            raise ValueError(
                f"Saldo insuficiente en {origen.nombre}. Saldo: {origen.saldo}"
            )
        origen.saldo -= cantidad
        self.saldo += cantidad
        print(
            f"Transferencia de {cantidad}€ de {origen.nombre} a {self.nombre}. "
            f"Saldos — {origen.nombre}: {origen.saldo}€, {self.nombre}: {self.saldo}€"
        )

    def agregar_dinero(self, cantidad: float):
        """Agrega dinero al saldo del usuario."""
        self.saldo += cantidad
        print(f"Se añadieron {cantidad}€ a {self.nombre}. Saldo actual: {self.saldo}€")


# ─────────────────────────────────────────────────────────────────────────────
# KATA 37
# Crea una función llamada procesar_texto que procesa un texto según la opción
# especificada: contar_palabras, reemplazar_palabras, eliminar_palabra.
# Estas opciones son otras funciones que se definen primero y se llaman dentro
# de procesar_texto.
#
# Caso de uso: comprueba el funcionamiento completo de procesar_texto.
# ─────────────────────────────────────────────────────────────────────────────
def contar_palabras(texto: str) -> dict:
    """Cuenta el número de veces que aparece cada palabra en el texto."""
    palabras = texto.lower().split()
    return {palabra: palabras.count(palabra) for palabra in set(palabras)}


def reemplazar_palabras(texto: str, palabra_original: str, palabra_nueva: str) -> str:
    """Reemplaza una palabra del texto por otra."""
    return texto.replace(palabra_original, palabra_nueva)


def eliminar_palabra(texto: str, palabra: str) -> str:
    """Elimina todas las apariciones de una palabra del texto."""
    return " ".join(w for w in texto.split() if w.lower() != palabra.lower())


def procesar_texto(texto: str, opcion: str, *args) -> str | dict:
    """
    Procesa un texto según la opción indicada:
      - 'contar'     → devuelve diccionario de frecuencias
      - 'reemplazar' → args: (palabra_original, palabra_nueva)
      - 'eliminar'   → args: (palabra,)
    """
    opciones = {
        "contar": contar_palabras,
        "reemplazar": reemplazar_palabras,
        "eliminar": eliminar_palabra,
    }
    if opcion not in opciones:
        raise ValueError(f"Opción '{opcion}' no válida. Usa: contar, reemplazar o eliminar.")
    return opciones[opcion](texto, *args)


# ─────────────────────────────────────────────────────────────────────────────
# KATA 38
# Genera un programa que nos diga si es de noche, de día o tarde según la hora
# proporcionada por el usuario.
# ─────────────────────────────────────────────────────────────────────────────
def momento_del_dia(hora: int) -> str:
    """Devuelve si es de día, tarde o noche según la hora (0-23)."""
    if not (0 <= hora <= 23):
        raise ValueError("La hora debe estar entre 0 y 23.")
    if 6 <= hora < 14:
        return "Es de día."
    elif 14 <= hora < 21:
        return "Es de tarde."
    else:
        return "Es de noche."


# ─────────────────────────────────────────────────────────────────────────────
# KATA 39
# Escribe un programa que determine qué calificación en texto tiene un alumno
# en base a su calificación numérica:
#   0  - 69  → insuficiente
#   70 - 79  → bien
#   80 - 89  → muy bien
#   90 - 100 → excelente
# ─────────────────────────────────────────────────────────────────────────────
def calificacion_texto(nota: int) -> str:
    """Devuelve la calificación en texto según la nota numérica."""
    if 0 <= nota <= 69:
        return "Insuficiente"
    elif 70 <= nota <= 79:
        return "Bien"
    elif 80 <= nota <= 89:
        return "Muy bien"
    elif 90 <= nota <= 100:
        return "Excelente"
    else:
        raise ValueError("La nota debe estar entre 0 y 100.")


# ─────────────────────────────────────────────────────────────────────────────
# KATA 40
# Escribe una función que tome dos parámetros: figura (una cadena que puede ser
# "rectangulo", "circulo" o "triangulo") y datos (una tupla con los datos
# necesarios para calcular el área de la figura).
# ─────────────────────────────────────────────────────────────────────────────
def calcular_area(figura: str, datos: tuple) -> float:
    """
    Calcula el área de una figura geométrica.
      - 'rectangulo': datos = (base, altura)
      - 'circulo':    datos = (radio,)
      - 'triangulo':  datos = (base, altura)
    """
    figura = figura.lower()
    if figura == "rectangulo":
        base, altura = datos
        return base * altura
    elif figura == "circulo":
        radio = datos[0]
        return math.pi * radio ** 2
    elif figura == "triangulo":
        base, altura = datos
        return (base * altura) / 2
    else:
        raise ValueError(f"Figura '{figura}' no reconocida.")


# ─────────────────────────────────────────────────────────────────────────────
# KATA 41
# Escribe un programa que utilice condicionales para determinar el monto final
# de una compra en una tienda en línea, después de aplicar un descuento:
#   1. Solicita al usuario el precio original del artículo.
#   2. Pregunta si tiene un cupón de descuento (sí/no).
#   3. Si responde sí, solicita el valor del cupón.
#   4. Aplica el descuento si el cupón es válido (mayor a 0).
#   5. Muestra el precio final.
#   6. Usa if, elif y else.
# ─────────────────────────────────────────────────────────────────────────────
def compra_con_descuento():
    """Calcula el precio final de una compra aplicando un cupón de descuento si procede."""
    try:
        precio = float(input("Introduce el precio original del artículo (€): "))
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")

        tiene_cupon = input("¿Tienes un cupón de descuento? (sí/no): ").strip().lower()

        if tiene_cupon in ("sí", "si"):
            descuento = float(input("Introduce el valor del cupón (€): "))
            if descuento > 0:
                precio_final = max(0, precio - descuento)
                print(f"Descuento aplicado: {descuento}€ → Precio final: {precio_final:.2f}€")
            else:
                print(f"Cupón no válido. Precio final sin descuento: {precio:.2f}€")
        else:
            print(f"Precio final sin descuento: {precio:.2f}€")

    except ValueError as e:
        print(f"Error: {e}")


# ═══════════════════════════════════════════════════════════════════════════════
# CASOS DE USO / DEMOSTRACIÓN
# ═══════════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":

    print("=" * 60)
    print("KATA 1 – Frecuencia de letras")
    print(frecuencia_letras("Hola Mundo"))

    print("\nKATA 2 – Doblar valores")
    print(doblar_valores([1, 2, 3, 4, 5]))

    print("\nKATA 3 – Palabras que contienen 'ar'")
    print(palabras_que_contienen(["arbol", "casa", "armario", "puerta"], "ar"))

    print("\nKATA 4 – Diferencia entre listas")
    print(diferencia_listas([10, 20, 30], [3, 5, 7]))

    print("\nKATA 5 – Media y estado")
    print(media_y_estado([4, 6, 7, 3]))

    print("\nKATA 6 – Factorial de 6")
    print(factorial(6))

    print("\nKATA 7 – Tuplas a strings")
    print(tuplas_a_strings([(1, "a"), (2, "b"), (3, "c")]))

    print("\nKATA 9 – Filtrar mascotas prohibidas")
    print(filtrar_mascotas(["Perro", "Gato", "Tigre", "Conejo", "Oso"]))

    print("\nKATA 10 – Promedio con excepción personalizada")
    try:
        print(promedio_con_excepcion([]))
    except ListaVaciaError as e:
        print(f"Excepción capturada: {e}")
    print(promedio_con_excepcion([4, 6, 8]))

    print("\nKATA 12 – Longitud de palabras")
    print(longitud_palabras("Python es un lenguaje genial"))

    print("\nKATA 13 – Mayúsculas y minúsculas sin repetir")
    print(mayusculas_minusculas("abcaab"))

    print("\nKATA 14 – Palabras que empiezan por 'p'")
    print(palabras_por_letra(["Python", "java", "PHP", "perl", "Ruby"], "p"))

    print("\nKATA 15 – Lambda: sumar 3 a cada número")
    print(sumar_tres([1, 2, 3, 4]))

    print("\nKATA 16 – Palabras más largas que 4 caracteres")
    print(palabras_mas_largas("El lenguaje Python es fantástico", 4))

    print("\nKATA 17 – Dígitos a número")
    print(digitos_a_numero([5, 7, 2]))

    print("\nKATA 18 – Estudiantes con calificación >= 90")
    alumnos = [
        {"nombre": "Ana",   "edad": 20, "calificacion": 95},
        {"nombre": "Luis",  "edad": 22, "calificacion": 85},
        {"nombre": "Marta", "edad": 21, "calificacion": 92},
    ]
    print(estudiantes_sobresalientes(alumnos))

    print("\nKATA 19 – Lambda: filtrar impares")
    print(filtrar_impares([1, 2, 3, 4, 5, 6, 7]))

    print("\nKATA 20 – Solo enteros (excluye bool)")
    print(solo_enteros([1, "hola", 2, "mundo", 3, True]))

    print("\nKATA 21 – Lambda: cubo de 4")
    print(cubo(4))

    print("\nKATA 22 – Producto total")
    print(producto_total([1, 2, 3, 4, 5]))

    print("\nKATA 23 – Concatenar palabras")
    print(concatenar_palabras(["Python", "es", "genial"]))

    print("\nKATA 24 – Diferencia total")
    print(diferencia_total([100, 20, 10, 5]))

    print("\nKATA 25 – Contar caracteres")
    print(contar_caracteres("Hola, mundo!"))

    print("\nKATA 26 – Lambda: resto de división 17 % 5")
    print(resto_division(17, 5))

    print("\nKATA 27 – Promedio")
    print(promedio([10, 20, 30, 40]))

    print("\nKATA 28 – Primer duplicado")
    print(primer_duplicado([3, 1, 4, 1, 5, 9, 2, 6, 5]))

    print("\nKATA 29 – Enmascarar")
    print(enmascarar("1234567890"))

    print("\nKATA 30 – Anagramas")
    print(son_anagramas("amor", "roma"))
    print(son_anagramas("hola", "mundo"))

    print("\nKATA 32 – Buscar empleado")
    empleados = [
        {"nombre": "Carlos García", "puesto": "Desarrollador"},
        {"nombre": "Laura Pérez",   "puesto": "Diseñadora"},
    ]
    print(buscar_empleado("Laura Pérez", empleados))
    print(buscar_empleado("Juan López", empleados))

    print("\nKATA 33 – Lambda: sumar dos listas")
    print(sumar_listas([1, 2, 3], [4, 5, 6]))

    print("\nKATA 34 – Clase Arbol")
    arbol = Arbol()
    arbol.crecer_tronco()
    arbol.nueva_rama()
    arbol.crecer_ramas()
    arbol.nueva_rama()
    arbol.nueva_rama()
    arbol.quitar_rama(1)
    print(arbol.info_arbol())

    print("\nKATA 36 – Clase UsuarioBanco")
    alicia = UsuarioBanco("Alicia", 100, True)
    bob    = UsuarioBanco("Bob",     50, True)
    bob.agregar_dinero(20)             # Bob: 50 + 20 = 70
    alicia.transferir_dinero(bob, 70)  # Bob: 0  | Alicia: 170
    alicia.retirar_dinero(50)          # Alicia: 120

    print("\nKATA 37 – procesar_texto")
    texto = "el gato come y el perro come también"
    print(procesar_texto(texto, "contar"))
    print(procesar_texto(texto, "reemplazar", "come", "duerme"))
    print(procesar_texto(texto, "eliminar", "el"))

    print("\nKATA 38 – Momento del día")
    for h in [3, 10, 17, 22]:
        print(f"  Hora {h}h → {momento_del_dia(h)}")

    print("\nKATA 39 – Calificación en texto")
    for nota in [55, 74, 83, 97]:
        print(f"  Nota {nota} → {calificacion_texto(nota)}")

    print("\nKATA 40 – Áreas de figuras")
    print(f"  Rectángulo 5×3  = {calcular_area('rectangulo', (5, 3))}")
    print(f"  Círculo r=4     = {calcular_area('circulo', (4,)):.4f}")
    print(f"  Triángulo 6×4   = {calcular_area('triangulo', (6, 4))}")
