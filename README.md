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
* ¿Qué partidos pertenecen a una competición?
* ¿En qué partidos ha jugado un equipo?
* ¿Qué partidos ha arbitrado un árbitro?


## Diagrama de clases de la ontología
![Diagrama de la ontologia](DiagramaOntologia.png)

## Estructura del Proyecto:
* `.gitignore`: archivo que genera git
* `DiagramaOntologia.png`: diagrama que abrimos en el README.md
* `Futbol.ttl`: Ontología base (vacía) con las clases, propiedades y reglas.
* `Pipfile` y `Pipfile.lock`: Archivos de gestión de dependencias.
* `README.md`: archivo donde se explica como usar el repositorio.
* `main.py`: Script principal de Python que realiza el procesamiento y poblado.
* `arbitrajes.csv`: Datos de qué persona arbitra qué partido.
* `jugadoresRelacionEquipos.csv`: Datos de jugadores, entrenadores y equipos.
* `jugadoresRelacionEventoPartido.csv`: Eventos del partido (goles, tarjetas, faltas).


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

## Explicación del codigo

### 1. Lógica de Inserción 

Se lee la ontología base vacía `Futbol.ttl` y se vincula el prefijo vacío `""`a la URI original
del proyecto (http://www.semanticweb.org/.../untitled-ontology-4/), que encontramos en las primeras
líneas de codigo de `Futbol.ttl`, debido a que nuestra ontología no tiene nombre asociado en el sistema. 
Esto garantiza que los individuos generados compartan el mismo espacio de nombres que las reglas
creadas en Protégé, permitiendo que el razonador los reconozca.

- Se ha realizado en formato Turtle porque de otra manera me daba conflicto.

Todo sujeto u objeto extraído de los CSV se declara inicialmente con el tipo genérico `OWL.NamedIndividual`.

En lugar de asignar clases con sus tipos como Jugador Courtois o Gol Ev_Gol_1, el código
genera aserciones de propiedades para que pueda inferir los tipos y otras relaciones a
a partir de esto. Por ejemplo, inserta la relación `Courtois, juega-en-equipo, RealMadrid`.
Al encender el Reasoner, este utilizará el dominio y rango de juega-en-equipo para inferir
automáticamente las clases y jerarquías correspondientes.

### 1. Lógica de Separación de Datos

Es la manera más simple que se me ha ocurrido para modelar todas las relaciones en el mínimo número
de csvs posibles, puesto que hacerlo en 1 todo sería más caótico. De esta manera:

- `jugadoresRelacionEquipos.csv`: Representa las relaciones entre un jugador y su equipo. Además,
permite gestionar la asignación de posiciones específicas como Defensa o Portero cuando aplica
para disparar reglas más concretas como ser titular.
- `arbitrajes.csv`: Aquí se especifican los partidos y los árbitros que los arbitran.
- `jugadoresRelacionEventoPartido.csv`: Representa los eventos que realiza un jugador en un partido
específico, de manera que gracias a las reglas de inserción con esta información ya lo tendríamos todo
conectado. Así se divide en dos partes:
  - Relación Acción: `Sujeto, Relacion_Sujeto_Evento, Evento_ID` -> Ej: Vinicius marca-gol Ev_Gol_1.
  - Relación Partido: `Evento_ID, Relacion_Evento_Partido, Partido` -> Ej: Ev_Gol_1 gol-provocado-en Clasico_Ida.

## Nota de esta rama

Archivo .ttl donde están todos los individuos necesarios para poner a prueba las
preguntas, ya están cargados en `Futbol.ttl`. Como hemos modificado los csvs para
que haya individuos y relaciones suficientes, hemos tenido que modificar también 
la lectura del csv 3 en el código.