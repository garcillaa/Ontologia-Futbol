# Script de Población Automática de mi Ontología sobre Futbol

Esta aplicación utiliza Python y la biblioteca `RDFlib` para poblar automáticamente una ontología OWL sobre el dominio del fútbol a partir de datos estructurados en archivos CSV.

## Estructura del Proyecto:
* `main.py`: Script principal de Python que realiza el procesamiento y poblado.
* `Futbol.ttl`: Ontología base (vacía) con las clases, propiedades y reglas.
* `jugadoresRelacionEquipos.csv`: Datos de jugadores, entrenadores y equipos.
* `arbitrajes.csv`: Datos de qué persona arbitra qué partido.
* `jugadoresRelacionEventoPartido.csv`: Eventos del partido (goles, tarjetas, faltas).
* `Pipfile` y `Pipfile.lock`: Archivos de gestión de dependencias.

## Requisitos y Gestor de Dependencias

Para tener una buena replicabilidad y que se pueda abrir de manera satisfactoria en otro dispositivo, este proyecto utiliza **Pipenv** como gestor de dependencias. Esto garantiza que el entorno virtual se construya con las versiones exactas de `rdflib` y `pandas` utilizadas durante el desarrollo.

Pipenv se ha instalado durante la practica con `pip install pipenv`.

## Instrucciones para replicar el entorno y ejecutar

1. **Clonar el repositorio:**
   ```bash
   git clone <AQUÍ_PONDRÁS_EL_ENLACE_A_TU_GITHUB>
   cd <NOMBRE_DE_LA_CARPETA>