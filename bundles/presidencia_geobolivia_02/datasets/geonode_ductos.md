---
type: "Dataset"
title: "Ductos del Estado Plurinacional de Bolivia, 2016"
description: "Este mapa presenta la distribución de los ductos en el territorio nacional, que son tuberías utilizadas para conducción de sólidos, gases o líquidos. Elaborado por Yacimientos Petroliferos Fiscales Bolivianos y puesto en conocimiento en la sección de cartografía del Instituto Geográfico Militar – I…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ductos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ductos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ductos/metadata.json"
    title: "Metadatos de geonode:ductos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ductos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ductos del Estado Plurinacional de Bolivia, 2016"
    alt_label:
      - "geonode:ductos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ductos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ductos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3451752
      sha256: "4f78965db9c0155bbd995a271309daffb1042899762f44f6c8a519a89c9d5849"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ductos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6515993
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ductos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 98692
      sha256: "9879e6928721363020f403d00c5ff704cd2f682077a044f753070d76b2e8720f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ductos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ductos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ductos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.322883, -22.041258, -57.750287, -16.306835]
---

# Ductos del Estado Plurinacional de Bolivia, 2016

Este mapa presenta la distribución de los ductos en el territorio nacional, que son tuberías utilizadas para conducción de sólidos, gases o líquidos. Elaborado por Yacimientos Petroliferos Fiscales Bolivianos y puesto en conocimiento en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia.

## Ficha técnica

- **Capa original:** `geonode:ductos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ductos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ductos)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 102
- **Extensión WGS84:** `[-70.322883, -22.041258, -57.750287, -16.306835]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ductos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ductos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ductos`).
[^metadata]: Metadatos de geonode:ductos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ductos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ductos/datapackage.json`).
