---
type: "Dataset"
title: "Monitoreo de Focos de Calor en Bolivia Satélite AQUA de Mayo a Junio_ INPE 2022"
description: "El mapa muestra la identificación y monitoreo de focos de calor en territorio nacional, información proporcionada por el satélite AQUA y procesada por el División de Procesamiento de Imágenes del INPE de fecha 01 de mayo al 30 de junio del 2022, los datos registrados durante este tiempo llegan a 6.…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aqua_inpe_2022_may_jun"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aqua_inpe_2022_may_jun)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aqua_inpe_2022_may_jun/metadata.json"
    title: "Metadatos de geonode:aqua_inpe_2022_may_jun en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aqua_inpe_2022_may_jun/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Monitoreo de Focos de Calor en Bolivia Satélite AQUA de Mayo a Junio_ INPE 2022"
    alt_label:
      - "geonode:aqua_inpe_2022_may_jun"
      - "geodatosbolivia_presidencia_geobolivia_geonode_aqua_inpe_2022_may_jun"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aqua_inpe_2022_may_jun/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 342030
      sha256: "a7a1f96d7d1e3baf220ffa5693c7bbdcc42603209b6a9349e7f27015293520c7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aqua_inpe_2022_may_jun/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2450113
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aqua_inpe_2022_may_jun/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 270545
      sha256: "3f19b5adb3d41a3703535600999c8ba5d192194f2f406555a80f3bd679a74e41"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aqua_inpe_2022_may_jun/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aqua_inpe_2022_may_jun/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aqua_inpe_2022_may_jun/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.11079, -22.6151, -57.80962, -10.633]
---

# Monitoreo de Focos de Calor en Bolivia Satélite AQUA de Mayo a Junio_ INPE 2022

El mapa muestra la identificación y monitoreo de focos de calor en territorio nacional, información proporcionada por el satélite AQUA y procesada por el División de Procesamiento de Imágenes del INPE de fecha 01 de mayo al 30 de junio del 2022, los datos registrados durante este tiempo llegan a 6.190 focos de calor. Información obtenida de la página web del Instituto Nacional de Investigaciones Espaciales del Brasil (INPE) en fecha 30 junio 2022.

## Ficha técnica

- **Capa original:** `geonode:aqua_inpe_2022_may_jun`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_aqua_inpe_2022_may_jun`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aqua_inpe_2022_may_jun)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6190
- **Extensión WGS84:** `[-69.11079, -22.6151, -57.80962, -10.633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aqua_inpe_2022_may_jun/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aqua_inpe_2022_may_jun) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aqua_inpe_2022_may_jun`).
[^metadata]: Metadatos de geonode:aqua_inpe_2022_may_jun en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aqua_inpe_2022_may_jun/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aqua_inpe_2022_may_jun/datapackage.json`).
