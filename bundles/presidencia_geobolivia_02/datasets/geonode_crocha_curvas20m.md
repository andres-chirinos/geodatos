---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Curvas de Nivel 20 metros, Bolivia"
description: "El mapa muestra las curvas de nivel cada 20 metros de la Cuenca del Río Rocha del departamento de Cochabamba a escala 1:20.000 que va de 2.460 a 5.020 metros sobre el nivel del mar, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_curvas20m"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_curvas20m)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_curvas20m/metadata.json"
    title: "Metadatos de geonode:crocha_curvas20m en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_curvas20m/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Curvas de Nivel 20 metros, Bolivia"
    alt_label:
      - "geonode:crocha_curvas20m"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crocha_curvas20m"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_curvas20m/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 61112618
      sha256: "af30029466715d3ed7ad2d5e24dc8b01a52e3940496988cfb451f31b951de546"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_curvas20m/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 123840276
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_curvas20m/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 12949013
      sha256: "40cff09a3afea39d6f686fc2bd6abd498bd7741b287eb2c4ad82bd8cfe55a02f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_curvas20m/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_curvas20m/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_curvas20m/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.53568, -17.869952, -65.581362, -17.231986]
---

# Plan Director Cuenca Río Rocha - Curvas de Nivel 20 metros, Bolivia

El mapa muestra las curvas de nivel cada 20 metros de la Cuenca del Río Rocha del departamento de Cochabamba a escala 1:20.000 que va de 2.460 a 5.020 metros sobre el nivel del mar,  información obtenida del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:crocha_curvas20m`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crocha_curvas20m`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_curvas20m)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16157
- **Extensión WGS84:** `[-66.53568, -17.869952, -65.581362, -17.231986]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_curvas20m/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_curvas20m) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_curvas20m`).
[^metadata]: Metadatos de geonode:crocha_curvas20m en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_curvas20m/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_curvas20m/datapackage.json`).
