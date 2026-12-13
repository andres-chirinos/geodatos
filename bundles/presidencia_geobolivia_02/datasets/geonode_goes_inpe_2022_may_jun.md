---
type: "Dataset"
title: "Monitoreo de Focos de Calor en Bolivia Satélite GOES de Mayo a Junio_ INPE 2022"
description: "El mapa muestra la identificación y monitoreo de focos de calor en territorio nacional, información proporcionada por el satélite GOES y procesada por el División de Procesamiento de Imágenes del INPE de fecha 01 de mayo al 30 de junio del 2020, los datos registrados durante este tiempo llegan a 65…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_goes_inpe_2022_may_jun"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_goes_inpe_2022_may_jun)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_goes_inpe_2022_may_jun/metadata.json"
    title: "Metadatos de geonode:goes_inpe_2022_may_jun en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_goes_inpe_2022_may_jun/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Monitoreo de Focos de Calor en Bolivia Satélite GOES de Mayo a Junio_ INPE 2022"
    alt_label:
      - "geonode:goes_inpe_2022_may_jun"
      - "geodatosbolivia_presidencia_geobolivia_geonode_goes_inpe_2022_may_jun"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_goes_inpe_2022_may_jun/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 699793
      sha256: "58d5f8523d7a2d938ae084809878846445fef8307799e62c8b7973fd2f5ae348"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_goes_inpe_2022_may_jun/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25550256
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_goes_inpe_2022_may_jun/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 290261
      sha256: "7813f3264ff61b98685b7ddd94096a49b8a5cff1ee820e85b4cea2e88b0b1278"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_goes_inpe_2022_may_jun/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_goes_inpe_2022_may_jun/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_goes_inpe_2022_may_jun/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.97, -22.04, -58.0, -10.33]
---

# Monitoreo de Focos de Calor en Bolivia Satélite GOES de Mayo a Junio_ INPE 2022

El mapa muestra la identificación y monitoreo de focos de calor en territorio nacional, información proporcionada por el satélite GOES y procesada por el División de Procesamiento de Imágenes del INPE de fecha 01 de mayo al 30 de junio del 2020, los datos registrados durante este tiempo llegan a 65.631 focos de calor. Información obtenida de la página web del Instituto Nacional de Investigaciones Espaciales del Brasil (INPE), al 30 de junio 2022.

## Ficha técnica

- **Capa original:** `geonode:goes_inpe_2022_may_jun`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_goes_inpe_2022_may_jun`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_goes_inpe_2022_may_jun)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 65631
- **Extensión WGS84:** `[-68.97, -22.04, -58.0, -10.33]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_goes_inpe_2022_may_jun/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_goes_inpe_2022_may_jun) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_goes_inpe_2022_may_jun`).
[^metadata]: Metadatos de geonode:goes_inpe_2022_may_jun en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_goes_inpe_2022_may_jun/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_goes_inpe_2022_may_jun/datapackage.json`).
