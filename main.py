import pandas as pd
from rdflib import Graph, Namespace, URIRef
from rdflib.namespace import RDF, OWL


def poblar_minimo_para_inferencia(ruta_base: str, ruta_salida: str) -> None:
    """
        Puebla la ontología base de fútbol a partir de archivos CSV utilizando RDFlib.

        El objetivo de este script es instanciar una ontologia. En lugar de declarar
        explícitamente las clases genéricas (RDF.type), genera aserciones de propiedades
        vinculando individuos. Esto permite delegar en el motor de inferencia la deducción
        automática de los tipos y otras relaciones para que se vea, al activarlo, que la
        base del conocimiento es consistente.

        Args:
            ruta_base (str): Ruta al archivo de la ontología original en formato Turtle (.ttl).
            ruta_salida (str): Ruta donde se guardará la nueva ontología poblada (.ttl).

        Returns:
            None
        """
    g = Graph()
    g.parse(ruta_base, format="turtle")

    # URI ONTOLOGIA
    FUTBOL = Namespace("http://www.semanticweb.org/garci/ontologies/2026/2/untitled-ontology-4/")
    g.bind("", FUTBOL)

    # LECTURA DEL CSV QUE RELACIONA A LOS JUGADORES CON LOS EQUIPOS
    df_vinculos = pd.read_csv("jugadoresRelacionEquipos.csv")
    for _, fila in df_vinculos.iterrows():
        sujeto = URIRef(FUTBOL[fila['Nombre']])
        destino = URIRef(FUTBOL[fila['Entidad_Destino']])
        relacion = URIRef(FUTBOL[fila['Relacion']])

        g.add((sujeto, RDF.type, OWL.NamedIndividual))
        g.add((destino, RDF.type, OWL.NamedIndividual))
        g.add((sujeto, relacion, destino))

        if fila['Posicion_Exacta'] != 'Ninguna':
            g.add((sujeto, RDF.type, URIRef(FUTBOL[fila['Posicion_Exacta']])))

    # 2. LECTURA DEL CSV QUE RELACIONA A LOS ARBITROS CON LOS PARTIDOS
    df_arbitrajes = pd.read_csv("arbitrajes.csv")
    for _, fila in df_arbitrajes.iterrows():
        arbitro = URIRef(FUTBOL[fila['Persona']])
        partido = URIRef(FUTBOL[fila['Partido']])

        g.add((arbitro, RDF.type, OWL.NamedIndividual))
        g.add((partido, RDF.type, OWL.NamedIndividual))
        g.add((arbitro, FUTBOL["arbitra-partido"], partido))

    # 3. LECTURA DEL CSV QUE RELACIONA A LOS JUGADORES CON LOS PARTIDOS Y LOS EVENTOS OCURRIDOS
    df_acciones = pd.read_csv("jugadoresRelacionEventoPartido.csv")

    for _, fila in df_acciones.iterrows():

        sujeto = URIRef(FUTBOL[fila['Sujeto']])
        relacion_accion = URIRef(FUTBOL[fila['Relacion_Sujeto_Evento']])

        # Comprobamos si la columna 'Partido' está vacía (NaN)
        if pd.isna(fila['Partido']):
            # En estas filas, el nombre del partido está realmente en la columna 'Evento_ID'
            partido_directo = URIRef(FUTBOL[fila['Evento_ID']])

            # Opcional: Declarar el partido como individuo por si no se ha hecho antes
            g.add((partido_directo, RDF.type, OWL.NamedIndividual))

            # Añadimos la tripleta directa: ej. (Paco_Botas, juega-como-portero-titular, Trofeo_Vendimia)
            g.add((sujeto, relacion_accion, partido_directo))

        else:
            evento = URIRef(FUTBOL[fila['Evento_ID']])
            partido = URIRef(FUTBOL[fila['Partido']])
            relacion_partido = URIRef(FUTBOL[fila['Relacion_Evento_Partido']])

            g.add((evento, RDF.type, OWL.NamedIndividual))

            g.add((sujeto, relacion_accion, evento))
            g.add((evento, relacion_partido, partido))

    # Guardado y mensaje final (exactamente igual que el tuyo)
    g.serialize(destination=ruta_salida, format="turtle")
    print(
        f"Ontología con {len(df_vinculos) + len(df_arbitrajes) + len(df_acciones)} aserciones guardada en: {ruta_salida}")


if __name__ == "__main__":
    poblar_minimo_para_inferencia("Futbol.ttl", "Futbol_poblada.ttl")