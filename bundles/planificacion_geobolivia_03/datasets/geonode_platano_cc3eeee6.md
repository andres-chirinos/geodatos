---
type: "Dataset"
title: "Platano"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_platano_cc3eeee6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_platano_cc3eeee6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_platano_cc3eeee6/metadata.json"
    title: "Metadatos de geonode:platano_cc3eeee6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_platano_cc3eeee6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Platano"
    alt_label:
      - "geonode:platano_cc3eeee6"
      - "geodatosbolivia_planificacion_geobolivia_geonode_platano_cc3eeee6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_platano_cc3eeee6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2747878
      sha256: "c9f5a9605a2ad2fd213c854c2a001e7daf44bceec94f179a758c0d34a71515b1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_platano_cc3eeee6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8000729
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_platano_cc3eeee6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 524759
      sha256: "186cbe923f983cc0925cfcb87f7af5ffda02cf959a68007e4cc6de334ab0e4be"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_platano_cc3eeee6/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_platano_cc3eeee6/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_platano_cc3eeee6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.575003, -20.535036, -57.636725, -9.66952]
---

# Platano

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:platano_cc3eeee6`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_platano_cc3eeee6`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_platano_cc3eeee6)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 79
- **Extensión WGS84:** `[-69.575003, -20.535036, -57.636725, -9.66952]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_platano_cc3eeee6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_platano_cc3eeee6) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_platano_cc3eeee6`).
[^metadata]: Metadatos de geonode:platano_cc3eeee6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_platano_cc3eeee6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_platano_cc3eeee6/datapackage.json`).
