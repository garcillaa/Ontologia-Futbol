# Script de Población Automática de mi Ontología sobre Futbol

Esta aplicación utiliza Python y la biblioteca `RDFlib` para poblar automáticamente una ontología OWL sobre el dominio del fútbol a partir de datos estructurados en archivos CSV.

## Dominio final de la ontología
El dominio en el que se va a desarrollar mi ontología
va a ser el `fútbol`.

En mi pueblo somos muchos los que nos gusta el fútbol. Jugamos partidos por diversión, pero nos gustaría
llevar un registro profesional de cara a mejorar cada día más para descubrir en qué área del fútbol somos mejores.

Para ello necesitamos saber a qué competición pertenece el equipo que se está jugando,
qué equipos están disputando el partido y cómo se estructuran los equipos por dentro
para consultar las estadísticas de cada jugador. Necesitamos un dominio en el que existan
equipos de fútbol que participen en competiciones que organicemos. Cada equipo está compuesto
por jugadores y un entrenador. Los jugadores pueden desempeñar diferentes posiciones dentro
del campo: portero, defensa, centrocampista o delantero. Además, pueden ser titulares o suplentes.
Los equipos se enfrentan entre sí en partidos. En cada partido intervienen dos equipos y un
árbitro encargado de dirigir el encuentro y sancionar las infracciones. Durante el partido, los 
jugadores pueden marcar goles. El equipo que marca más goles resulta ganador del partido.
Asimismo, los jugadores pueden cometer faltas. Estas faltas pueden ser sancionadas con tarjetas
amarillas o tarjetas rojas. Una tarjeta roja implica la expulsión del jugador.

Por lo tanto, con esta ontología podremos modelar información futbolística de manera estructurada,
realizar consultas sobre jugadores, equipos y partidos y resolver preguntas estadísticas y
organizativas en nuestros partidos y campeonatos. Dado que es una simulación y estamos descubriendo
nuestro ámbito dentro del fútbol, una persona puede participar en un partido como jugador, en otro
como entrenador y en otro como árbitro. 


## Preguntas que debe de responder
* ¿Qué jugadores pertenecen a un equipo?
* ¿Quién es el entrenador de un equipo?
* ¿Qué posición ocupa un jugador?
* ¿Qué jugadores son titulares en un equipo?
* ¿Un entrenador puede hacer una falta?
* ¿Un portero puede ser delantero?
* ¿Qué jugador ha marcado un gol en un partido?
* ¿Cuántos goles ha marcado un jugador?
* ¿Qué equipo ganó un partido?
* ¿Qué jugadores han recibido tarjeta amarilla?
* ¿Qué jugadores han sido expulsados?
* ¿Cuál es el entrenador de un equipo?
* ¿En qué partidos ha jugado un equipo?
* ¿Qué partidos ha arbitrado un árbitro?


## Diagrama de clases de la ontología
![Diagrama de la ontologia](DiagramaOntologia.png)

## Estructura del Proyecto:
* `main.py`: Script principal de Python que realiza el procesamiento y poblado.
* `Futbol.ttl`: Ontología base (vacía) con las clases, propiedades y reglas.
* `jugadoresRelacionEquipos.csv`: Datos de jugadores, entrenadores y equipos.
* `arbitrajes.csv`: Datos de qué persona arbitra qué partido.
* `jugadoresRelacionEventoPartido.csv`: Eventos del partido (goles, tarjetas, faltas).
* `Pipfile` y `Pipfile.lock`: Archivos de gestión de dependencias.

## Requisitos y Gestor de Dependencias

Para tener una buena replicabilidad y que se pueda abrir de manera satisfactoria 
en otro dispositivo, este proyecto utiliza **Pipenv** como gestor de dependencias.
Esto garantiza que el entorno virtual se construya con las versiones exactas de
`rdflib` y `pandas` utilizadas durante el desarrollo.

Pipenv se ha instalado durante la practica con `pip install pipenv`.

## Instrucciones para replicar el entorno y ejecutar

1. **Clonar el repositorio:**
    ```bash
    git clone <https://github.com/garcillaa/Ontologia-Futbol.git>
    cd <NOMBRE_DE_TU_CARPETA>
    ````
2. **Ejecuta `pipenv install` en la raíz del proyecto.** 

    Pipenv leerá el archivo Pipfile.lock e instalará todo automáticamente en un entorno aislado.


3. **Ejecutar `pipenv run python main.py`**
    
    El script leerá los CSV y la ontología base, generando un nuevo archivo llamado Futbol_poblada.ttl


4. **Comprobación en Protege**

    - Abre el archivo generado Futbol_poblada.ttl en Protege.
    - Comprueba que efectivamente en "Indiviuals" hay individuos cargados con propiedades.
    - Ve a Reasoner y dale a "Start reasoner".
    - Podrás observar cómo el sistema ha inferido automáticamente las clases de los individuos
   (ej. quién es Árbitro, quién es Entrenador, qué evento es un Gol) y las relaciones complejas
   de los partidos, resaltadas con fondo amarillo.