from collections import Counter
# BIBLIOTECA
biblioteca = {
    "B001": {
        "titulo": "Cien Años de Soledad",
        "autor": "García Márquez",
        "anio": 1967,
        "palabras_clave": ["realismo", "magia", "familia"]
    },

    "B002": {
        "titulo": "Python Tricks",
        "autor": "Dan Bader",
        "anio": 2017,
        "palabras_clave": ["python", "programación", "trucos"]
    }
}

# Agregar 3 libros

biblioteca["B003"] = {
    "titulo": "Clean Code",
    "autor": "Robert Martin",
    "anio": 2008,
    "palabras_clave": ["codigo", "programación", "calidad"]
}

biblioteca["B004"] = {
    "titulo": "El Principito",
    "autor": "Antoine de Saint-Exupéry",
    "anio": 1943,
    "palabras_clave": ["amistad", "aventura", "familia"]
}

biblioteca["B005"] = {
    "titulo": "Aprende Python",
    "autor": "Dan Bader",
    "anio": 2020,
    "palabras_clave": ["python", "codigo", "trucos"]
}


# Buscar por autor


def buscar_por_autor(biblioteca, autor):
    return [
        libro["titulo"]
        for libro in biblioteca.values()
        if libro["autor"] == autor
    ]

print("Libros de Dan Bader:")
print(buscar_por_autor(biblioteca, "Dan Bader"))


# Agrupar por año


def agrupar_por_anio(biblioteca):

    resultado = {}

    for id_libro, libro in biblioteca.items():

        anio = libro["anio"]

        if anio not in resultado:
            resultado[anio] = []

        resultado[anio].append(id_libro)

    return resultado

print("\nAgrupados por año")
print(agrupar_por_anio(biblioteca))

# Autor con más libros


autores = [libro["autor"] for libro in biblioteca.values()]

contador = Counter(autores)

print("\nAutor con más libros:")
print(contador.most_common(1))


# Conjuntos


libro_A = {"python", "codigo", "diccionario", "conjunto", "arbol", "datos"}

libro_B = {"python", "java", "arbol", "estructura", "datos", "algoritmo"}

libro_C = {"magia", "familia", "realismo", "tiempo", "soledad"}


# Intersección


comunes = libro_A & libro_B

print("\nPalabras en común")
print(comunes)


# Similitud Jaccard


similitud = len(libro_A & libro_B) / len(libro_A | libro_B)

print("\nSimilitud:")
print(similitud)


# Diferencia


print("\nSolo en A")
print(libro_A - libro_B)


# Detectar plagio


def detectar_plagio(set1, set2, umbral=0.5):

    similitud = len(set1 & set2) / len(set1 | set2)

    return similitud > umbral

print("\n¿Hay plagio?")
print(detectar_plagio(libro_A, libro_B))


# Todas las palabras clave


todas = set()

for libro in biblioteca.values():
    todas.update(libro["palabras_clave"])

print("\nTodas las palabras clave")
print(todas)


# Palabras repetidas


contador = Counter()

for libro in biblioteca.values():
    contador.update(libro["palabras_clave"])

print("\nPalabras en al menos dos libros")

for palabra, cantidad in contador.items():
    if cantidad >= 2:
        print(palabra)