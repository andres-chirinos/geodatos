---
type: "Dataset"
title: "Escenarios Deportivos XI Juegos Sudamericanos Cochabamba 2018, Bolivia"
description: "Los Juegos Suramericanos Cochabamba 2018 en su décima primera versión, es el evento polideportivo más importante de la región sur del continente, en el que participan atletas de los países de Suramérica y algunos países del Caribe, los deportes a realizarse son: Acuáticos, Atletismo, Baloncesto, Ba…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_xi_juegos_sudamericanos_2018_b8577f5f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_xi_juegos_sudamericanos_2018_b8577f5f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_xi_juegos_sudamericanos_2018_b8577f5f/metadata.json"
    title: "Metadatos de geonode:xi_juegos_sudamericanos_2018_b8577f5f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_xi_juegos_sudamericanos_2018_b8577f5f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Escenarios Deportivos XI Juegos Sudamericanos Cochabamba 2018, Bolivia"
    alt_label:
      - "geonode:xi_juegos_sudamericanos_2018_b8577f5f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_xi_juegos_sudamericanos_2018_b8577f5f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_xi_juegos_sudamericanos_2018_b8577f5f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7010
      sha256: "3442ab8d134dda7abd38535c2c3afb28ec967c7255cee7c7018869692cccf89a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_xi_juegos_sudamericanos_2018_b8577f5f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15408
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_xi_juegos_sudamericanos_2018_b8577f5f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19116
      sha256: "4a6006368e4911f03afdb10667ba472503eaa8ac6a90c308107f72770d984c96"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_xi_juegos_sudamericanos_2018_b8577f5f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_xi_juegos_sudamericanos_2018_b8577f5f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_xi_juegos_sudamericanos_2018_b8577f5f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.08733, -17.60003, -64.5417, -16.53211]
---

# Escenarios Deportivos XI Juegos Sudamericanos Cochabamba 2018, Bolivia

Los Juegos Suramericanos Cochabamba 2018 en su décima primera versión, es el evento polideportivo más importante de la región sur del continente, en el que participan atletas de los países de Suramérica y algunos países del Caribe, los deportes a realizarse son: Acuáticos, Atletismo, Baloncesto, Balonmano, Bádminton, Bowling, Boxeo, Canotaje, Ciclismo, Ecuestre, Esgrima, Esquí, Fútbol, Gimnasia, Golf, Hockey, Judo, Karate, Pesas, Lucha, Patinaje, Remo, Tenis, Tiro, Triatlón, Vela y Voleibol. El mapa localiza los escenarios deportivos donde se realizaran los juegos suramericanos del 26 de mayo al 08 de junio del presente año, en el departamento de Cochabamba, solo el Bowling se realizará en el Departamento de La Paz.

## Ficha técnica

- **Capa original:** `geonode:xi_juegos_sudamericanos_2018_b8577f5f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_xi_juegos_sudamericanos_2018_b8577f5f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_xi_juegos_sudamericanos_2018_b8577f5f)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-68.08733, -17.60003, -64.5417, -16.53211]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_xi_juegos_sudamericanos_2018_b8577f5f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_xi_juegos_sudamericanos_2018_b8577f5f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_xi_juegos_sudamericanos_2018_b8577f5f`).
[^metadata]: Metadatos de geonode:xi_juegos_sudamericanos_2018_b8577f5f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_xi_juegos_sudamericanos_2018_b8577f5f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_xi_juegos_sudamericanos_2018_b8577f5f/datapackage.json`).
