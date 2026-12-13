---
type: "Dataset"
title: "Lt 16/10/2023"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lt_16102023_fbab3901"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lt_16102023_fbab3901)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_16102023_fbab3901/metadata.json"
    title: "Metadatos de geonode:lt_16102023_fbab3901 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_16102023_fbab3901/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lt 16/10/2023"
    alt_label:
      - "geonode:lt_16102023_fbab3901"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lt_16102023_fbab3901"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lt_16102023_fbab3901/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3420729
      sha256: "fb4c7a0e705263c11575e1706b5077c46f98aad3d14aa48fd179168e5d9bdca6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lt_16102023_fbab3901/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8669942
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lt_16102023_fbab3901/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 310666
      sha256: "6c4d73555b2dfa47b75f1f47c475c7b315632c08962a894e01b663900a66dbd5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_16102023_fbab3901/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_16102023_fbab3901/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_16102023_fbab3901/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.091777, -16.596057, -68.579162, -15.234004]
---

# Lt 16/10/2023

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:lt_16102023_fbab3901`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lt_16102023_fbab3901`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lt_16102023_fbab3901)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-70.091777, -16.596057, -68.579162, -15.234004]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_16102023_fbab3901/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lt_16102023_fbab3901) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lt_16102023_fbab3901`).
[^metadata]: Metadatos de geonode:lt_16102023_fbab3901 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_16102023_fbab3901/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lt_16102023_fbab3901/datapackage.json`).
