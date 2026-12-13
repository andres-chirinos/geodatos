---
type: "Dataset"
title: "Generación eléctrica del SIN (12/02/2020)"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gen_sin_20200212_5fdb95bd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_gen_sin_20200212_5fdb95bd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gen_sin_20200212_5fdb95bd/metadata.json"
    title: "Metadatos de geonode:gen_sin_20200212_5fdb95bd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gen_sin_20200212_5fdb95bd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Generación eléctrica del SIN (12/02/2020)"
    alt_label:
      - "geonode:gen_sin_20200212_5fdb95bd"
      - "geodatosbolivia_planificacion_geobolivia_geonode_gen_sin_20200212_5fdb95bd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gen_sin_20200212_5fdb95bd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6866
      sha256: "6a92b4245da2aaa8a4d5b8e49e21d565c270a4b90bae5b58d4fc9933044f8097"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gen_sin_20200212_5fdb95bd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16646
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gen_sin_20200212_5fdb95bd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25229
      sha256: "582b9154b712e5040916376ea254b9ea9b56325c8c19bf31bf4fed76f995cabe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gen_sin_20200212_5fdb95bd/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gen_sin_20200212_5fdb95bd/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gen_sin_20200212_5fdb95bd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.181144, -21.835192, -63.139838, -13.747522]
---

# Generación eléctrica del SIN (12/02/2020)

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:gen_sin_20200212_5fdb95bd`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_gen_sin_20200212_5fdb95bd`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gen_sin_20200212_5fdb95bd)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 54
- **Extensión WGS84:** `[-68.181144, -21.835192, -63.139838, -13.747522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gen_sin_20200212_5fdb95bd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_gen_sin_20200212_5fdb95bd) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gen_sin_20200212_5fdb95bd`).
[^metadata]: Metadatos de geonode:gen_sin_20200212_5fdb95bd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gen_sin_20200212_5fdb95bd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gen_sin_20200212_5fdb95bd/datapackage.json`).
