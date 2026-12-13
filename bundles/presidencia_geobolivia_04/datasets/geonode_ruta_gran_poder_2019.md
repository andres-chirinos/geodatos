---
type: "Dataset"
title: "Entrada Folklórica del Señor Jesús de Gran Poder - La Paz_ Bolivia 2019"
description: "El mapa muestra el recorrido de la entrada folklórica del Señor de Gran Poder, una de las celebraciones más grandes e importantes de Bolivia y particularmente de La Paz con un recorrido aproximado de 5 kilómetros. La concentración se inicia en la avenida Baptista esquina Calatayud, luego los devoto…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ruta_gran_poder_2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ruta_gran_poder_2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ruta_gran_poder_2019/metadata.json"
    title: "Metadatos de geonode:ruta_gran_poder_2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ruta_gran_poder_2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Entrada Folklórica del Señor Jesús de Gran Poder - La Paz_ Bolivia 2019"
    alt_label:
      - "geonode:ruta_gran_poder_2019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ruta_gran_poder_2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ruta_gran_poder_2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5331
      sha256: "f77e0f706715e2f42dda733fd92a5f1eca0d63d862db6b2fe1f6ca37b57dd16c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ruta_gran_poder_2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3094
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ruta_gran_poder_2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17188
      sha256: "e43dd86598b3869eb4bd1594b559a31e901edb687eaa2a89f58b66dd3539c95f"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ruta_gran_poder_2019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ruta_gran_poder_2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ruta_gran_poder_2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.147756, -16.500771, -68.128059, -16.490775]
---

# Entrada Folklórica del Señor Jesús de Gran Poder - La Paz_ Bolivia 2019

El mapa muestra el recorrido de la entrada folklórica del Señor de Gran Poder, una de las celebraciones más grandes e importantes de Bolivia y particularmente de La Paz con un recorrido aproximado de 5 kilómetros. La concentración se inicia en la avenida Baptista esquina Calatayud, luego los devotos continuarán por la plaza Garita de Lima, avenidas Tumusla, Buenos Aires, Sebastián Segurola, Vicente Ochoa, Antonio Gallardo, plaza Gran Poder, calles Sagárnaga, Illampu, plaza Eguino, avenidas Pando, Montes, Mariscal Santa Cruz, Camacho y Simón Bolívar, para finalizar en la avenida Simón Bolívar esquina Wenceslao Argandoña (campo ferial del Parque Urbano Central), este año la entrada fue el 15 de junio. Esta fiesta es un símbolo del sincretismo religioso que mezcla tradiciones católicas y costumbres aymaras. Los participantes realizan su promesa al Señor, comprometiéndose a bailar durante tres años consecutivos, para que sus deseos se hagan realidad. La fastuosa entrada, con ritmos de la morenada, diablada, caporal, kullawada, tinku, salay, tobas, entre otros, con coloridos trajes y la alegría de los danzarines, participaron 72 fraternidades, de las cuales 22 son danzas pesadas, como la morenada. El proceso técnico de digitalización y georeferenciación fue realizado por GeoBolivia con el dato obtenido del Ministerio de Culturas y Turismo a junio 2019.

## Ficha técnica

- **Capa original:** `geonode:ruta_gran_poder_2019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ruta_gran_poder_2019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ruta_gran_poder_2019)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.147756, -16.500771, -68.128059, -16.490775]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ruta_gran_poder_2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ruta_gran_poder_2019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ruta_gran_poder_2019`).
[^metadata]: Metadatos de geonode:ruta_gran_poder_2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ruta_gran_poder_2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ruta_gran_poder_2019/datapackage.json`).
