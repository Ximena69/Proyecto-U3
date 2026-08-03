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