---
type: "Dataset"
title: "Siphocampylusvatkeanus"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_siphocampylusvatkeanus_f129298d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_siphocampylusvatkeanus_f129298d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_siphocampylusvatkeanus_f129298d/metadata.json"
    title: "Metadatos de geonode:siphocampylusvatkeanus_f129298d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_siphocampylusvatkeanus_f129298d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Siphocampylusvatkeanus"
    alt_label:
      - "geonode:siphocampylusvatkeanus_f129298d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_siphocampylusvatkeanus_f129298d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_siphocampylusvatkeanus_f129298d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3836
      sha256: "ff19d33ba81a38aa2302603eeaf43625526dd07af744a5a4fef2c7b7b4ed9a5b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_siphocampylusvatkeanus_f129298d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22479
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_siphocampylusvatkeanus_f129298d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18793
      sha256: "56b973bf8c4d76ed0176ec62827eab0a369d3149ec41dfa218793acdc7d4de38"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_siphocampylusvatkeanus_f129298d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_siphocampylusvatkeanus_f129298d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_siphocampylusvatkeanus_f129298d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.008328, -15.766664, -68.599994, -14.583331]
---

# Siphocampylusvatkeanus

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:siphocampylusvatkeanus_f129298d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_siphocampylusvatkeanus_f129298d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_siphocampylusvatkeanus_f129298d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 52
- **Extensión WGS84:** `[-69.008328, -15.766664, -68.599994, -14.583331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_siphocampylusvatkeanus_f129298d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_siphocampylusvatkeanus_f129298d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_siphocampylusvatkeanus_f129298d`).
[^metadata]: Metadatos de geonode:siphocampylusvatkeanus_f129298d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_siphocampylusvatkeanus_f129298d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_siphocampylusvatkeanus_f129298d/datapackage.json`).
