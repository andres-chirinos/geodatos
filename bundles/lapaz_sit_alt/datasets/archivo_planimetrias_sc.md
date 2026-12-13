---
type: "Dataset"
title: "Planimetrias"
description: "Planimetrias fuera de linea"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_archivo_planimetrias_sc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_archivo_planimetrias_sc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_planimetrias_sc/metadata.json"
    title: "Metadatos de archivo:planimetrias_SC en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_planimetrias_sc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Planimetrias"
    alt_label:
      - "archivo:planimetrias_SC"
      - "geodatosbolivia_lapaz_sit_alt_archivo_planimetrias_sc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_archivo_planimetrias_sc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2443498
      sha256: "2c141f1c31e619b593287663dfa66f396d5a87b2c7841462f90b4c5541cdbda9"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_archivo_planimetrias_sc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8280475
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_archivo_planimetrias_sc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 387085
      sha256: "39f848a4cbbb4fe611c3438e43c4f012c099cf0680313365536a634350c376e7"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_planimetrias_sc/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_planimetrias_sc/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_planimetrias_sc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171093, -16.645158, -68.018836, -16.430427]
---

# Planimetrias

Planimetrias fuera de linea

## Ficha técnica

- **Capa original:** `archivo:planimetrias_SC`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_archivo_planimetrias_sc`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_archivo_planimetrias_sc)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 662
- **Extensión WGS84:** `[-68.171093, -16.645158, -68.018836, -16.430427]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_planimetrias_sc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_archivo_planimetrias_sc) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_archivo_planimetrias_sc`).
[^metadata]: Metadatos de archivo:planimetrias_SC en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_planimetrias_sc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/archivo_planimetrias_sc/datapackage.json`).
