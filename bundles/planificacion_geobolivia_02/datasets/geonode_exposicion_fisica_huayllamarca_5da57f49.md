---
type: "Dataset"
title: "Exposicion fisica huayllamarca"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_exposicion_fisica_huayllamarca_5da57f49"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_exposicion_fisica_huayllamarca_5da57f49)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_exposicion_fisica_huayllamarca_5da57f49/metadata.json"
    title: "Metadatos de geonode:exposicion_fisica_huayllamarca_5da57f49 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_exposicion_fisica_huayllamarca_5da57f49/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Exposicion fisica huayllamarca"
    alt_label:
      - "geonode:exposicion_fisica_huayllamarca_5da57f49"
      - "geodatosbolivia_planificacion_geobolivia_geonode_exposicion_fisica_huayllamarca_5da57f49"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_exposicion_fisica_huayllamarca_5da57f49/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 296003
      sha256: "557a20705960ed525abbde0b8aaa07ed1db07525fb0bbbed518c399faad4cfa7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_exposicion_fisica_huayllamarca_5da57f49/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 984704
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_exposicion_fisica_huayllamarca_5da57f49/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 155969
      sha256: "ff5f267018c32a958ee173cab0eccebd9b41047dfcf6c84be3e073e49fb0766d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_exposicion_fisica_huayllamarca_5da57f49/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_exposicion_fisica_huayllamarca_5da57f49/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_exposicion_fisica_huayllamarca_5da57f49/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.05525, -18.084202, -67.584991, -17.723827]
---

# Exposicion fisica huayllamarca

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:exposicion_fisica_huayllamarca_5da57f49`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_exposicion_fisica_huayllamarca_5da57f49`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_exposicion_fisica_huayllamarca_5da57f49)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-68.05525, -18.084202, -67.584991, -17.723827]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_exposicion_fisica_huayllamarca_5da57f49/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_exposicion_fisica_huayllamarca_5da57f49) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_exposicion_fisica_huayllamarca_5da57f49`).
[^metadata]: Metadatos de geonode:exposicion_fisica_huayllamarca_5da57f49 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_exposicion_fisica_huayllamarca_5da57f49/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_exposicion_fisica_huayllamarca_5da57f49/datapackage.json`).
