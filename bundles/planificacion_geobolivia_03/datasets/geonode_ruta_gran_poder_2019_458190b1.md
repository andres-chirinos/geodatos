---
type: "Dataset"
title: "Entrada Folklórica del Señor Jesús de Gran Poder - La Paz, Bolivia (2019)"
description: "Información geoespacial del recorrido de la entrada folklórica del Señor de Gran Poder, una de las celebraciones más grandes e importantes de Bolivia y particularmente de La Paz con un recorrido aproximado de 5 kilómetros. La concentración se inicia en la avenida Baptista esquina Calatayud, luego l…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ruta_gran_poder_2019_458190b1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ruta_gran_poder_2019_458190b1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruta_gran_poder_2019_458190b1/metadata.json"
    title: "Metadatos de geonode:ruta_gran_poder_2019_458190b1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruta_gran_poder_2019_458190b1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Entrada Folklórica del Señor Jesús de Gran Poder - La Paz, Bolivia (2019)"
    alt_label:
      - "geonode:ruta_gran_poder_2019_458190b1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ruta_gran_poder_2019_458190b1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ruta_gran_poder_2019_458190b1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5142
      sha256: "dc2516552f50dbe22a36c43ecdc4c8aaeb4f74b14aa3054f9469cd63f39dfb17"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ruta_gran_poder_2019_458190b1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3107
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ruta_gran_poder_2019_458190b1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17188
      sha256: "e43dd86598b3869eb4bd1594b559a31e901edb687eaa2a89f58b66dd3539c95f"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruta_gran_poder_2019_458190b1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruta_gran_poder_2019_458190b1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruta_gran_poder_2019_458190b1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.147756, -16.500771, -68.128059, -16.490775]
---

# Entrada Folklórica del Señor Jesús de Gran Poder - La Paz, Bolivia (2019)

Información geoespacial del recorrido de la entrada folklórica del Señor de Gran Poder, una de las celebraciones más grandes e importantes de Bolivia y particularmente de La Paz con un recorrido aproximado de 5 kilómetros. La concentración se inicia en la avenida Baptista esquina Calatayud, luego los devotos continuarán por la plaza Garita de Lima, avenidas Tumusla, Buenos Aires, Sebastián Segurola, Vicente Ochoa, Antonio Gallardo, plaza Gran Poder, calles Sagárnaga, Illampu, plaza Eguino, avenidas Pando, Montes, Mariscal Santa Cruz, Camacho y Simón Bolívar, para finalizar en la avenida Simón Bolívar esquina Wenceslao Argandoña (campo ferial del Parque Urbano Central), este año la entrada fue el 15 de junio. Esta fiesta es un símbolo del sincretismo religioso que mezcla tradiciones católicas y costumbres aymaras. Los participantes realizan su promesa al Señor, comprometiéndose a bailar durante tres años consecutivos, para que sus deseos se hagan realidad. La fastuosa entrada, con ritmos de la morenada, diablada, caporal, kullawada, tinku, salay, tobas, entre otros, con coloridos trajes y la alegría de los danzarines, participaron 72 fraternidades, de las cuales 22 son danzas pesadas, como la morenada. El proceso técnico de digitalización y georeferenciación fue realizado por GeoBolivia con el dato obtenido del Ministerio de Culturas y Turismo a junio 2019.

## Ficha técnica

- **Capa original:** `geonode:ruta_gran_poder_2019_458190b1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ruta_gran_poder_2019_458190b1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ruta_gran_poder_2019_458190b1)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.147756, -16.500771, -68.128059, -16.490775]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruta_gran_poder_2019_458190b1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ruta_gran_poder_2019_458190b1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ruta_gran_poder_2019_458190b1`).
[^metadata]: Metadatos de geonode:ruta_gran_poder_2019_458190b1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruta_gran_poder_2019_458190b1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruta_gran_poder_2019_458190b1/datapackage.json`).
