---
type: "Dataset"
title: "Ductos del Estado Plurinacional de Bolivia (2016)"
description: "Información geoespcial de la distribución de los ductos en el territorio nacional, que son tuberías utilizadas para conducción de sólidos, gases o líquidos. Elaborado por Yacimientos Petroliferos Fiscales Bolivianos y puesto en conocimiento en la sección de cartografía del Instituto Geográfico Mili…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ductos_5b045521"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ductos_5b045521)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ductos_5b045521/metadata.json"
    title: "Metadatos de geonode:ductos_5b045521 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ductos_5b045521/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ductos del Estado Plurinacional de Bolivia (2016)"
    alt_label:
      - "geonode:ductos_5b045521"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ductos_5b045521"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ductos_5b045521/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2067369
      sha256: "9e5c37a53782a2ebe58ef028ffb2fe630ff112ff7a32db9fa74384e65289ad86"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ductos_5b045521/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4364706
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ductos_5b045521/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 98692
      sha256: "9879e6928721363020f403d00c5ff704cd2f682077a044f753070d76b2e8720f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ductos_5b045521/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ductos_5b045521/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ductos_5b045521/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.322883, -22.041258, -57.750287, -16.306835]
---

# Ductos del Estado Plurinacional de Bolivia (2016)

Información geoespcial de la distribución de los ductos en el territorio nacional, que son tuberías utilizadas para conducción de sólidos, gases o líquidos. Elaborado por Yacimientos Petroliferos Fiscales Bolivianos y puesto en conocimiento en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia.

## Ficha técnica

- **Capa original:** `geonode:ductos_5b045521`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ductos_5b045521`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ductos_5b045521)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 102
- **Extensión WGS84:** `[-70.322883, -22.041258, -57.750287, -16.306835]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ductos_5b045521/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ductos_5b045521) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ductos_5b045521`).
[^metadata]: Metadatos de geonode:ductos_5b045521 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ductos_5b045521/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ductos_5b045521/datapackage.json`).
