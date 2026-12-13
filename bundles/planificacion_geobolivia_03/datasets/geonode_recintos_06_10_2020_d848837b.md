---
type: "Dataset"
title: "Localización de Recintos Electorales - Elecciones Generales (2020)"
description: "Localizaciones de los recintos electorales para las elecciones generales 2020 que se desarrollaran este domingo 18 de octubre del presente año en todo el territorio nacional, son un total de 5.368 recintos. Un recinto electoral es la infraestructura o ambiente ubicado en un asiento electoral, donde…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_recintos_06_10_2020_d848837b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_recintos_06_10_2020_d848837b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_recintos_06_10_2020_d848837b/metadata.json"
    title: "Metadatos de geonode:recintos_06_10_2020_d848837b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_recintos_06_10_2020_d848837b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Recintos Electorales - Elecciones Generales (2020)"
    alt_label:
      - "geonode:recintos_06_10_2020_d848837b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_recintos_06_10_2020_d848837b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_recintos_06_10_2020_d848837b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 394221
      sha256: "40907007cfa35ba7a04dec920e760ffb1181541ff5f621c8481d508b960b05da"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_recintos_06_10_2020_d848837b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2375496
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_recintos_06_10_2020_d848837b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 118499
      sha256: "96ee1562dcf239c0e225e1f5cee254b19587b6d89c73ba3e8d57e177b71bd851"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_recintos_06_10_2020_d848837b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_recintos_06_10_2020_d848837b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_recintos_06_10_2020_d848837b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.56477, -22.8059, -57.70963, -10.057803]
---

# Localización de Recintos Electorales - Elecciones Generales (2020)

Localizaciones de los recintos electorales para las elecciones generales 2020 que se desarrollaran este domingo 18 de octubre del presente año en todo el territorio nacional, son un total de 5.368 recintos. Un recinto electoral es la infraestructura o ambiente ubicado en un asiento electoral, donde se instalan una o varias mesas de sufragio para que la ciudadanía habilitada concurra a emitir su voto en el proceso electoral. Información proporcionada por la Unidad de Geografía y Logística Electoral del Tribunal Supremo Electoral que es parte del Órgano Electoral Plurinacional de Bolivia en fecha 13 de octubre del 2020.

## Ficha técnica

- **Capa original:** `geonode:recintos_06_10_2020_d848837b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_recintos_06_10_2020_d848837b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_recintos_06_10_2020_d848837b)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5368
- **Extensión WGS84:** `[-69.56477, -22.8059, -57.70963, -10.057803]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_recintos_06_10_2020_d848837b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_recintos_06_10_2020_d848837b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_recintos_06_10_2020_d848837b`).
[^metadata]: Metadatos de geonode:recintos_06_10_2020_d848837b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_recintos_06_10_2020_d848837b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_recintos_06_10_2020_d848837b/datapackage.json`).
