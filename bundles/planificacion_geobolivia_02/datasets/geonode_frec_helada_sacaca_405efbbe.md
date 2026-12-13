---
type: "Dataset"
title: "Frec helada sacaca"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_frec_helada_sacaca_405efbbe"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_frec_helada_sacaca_405efbbe)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frec_helada_sacaca_405efbbe/metadata.json"
    title: "Metadatos de geonode:frec_helada_sacaca_405efbbe en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frec_helada_sacaca_405efbbe/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Frec helada sacaca"
    alt_label:
      - "geonode:frec_helada_sacaca_405efbbe"
      - "geodatosbolivia_planificacion_geobolivia_geonode_frec_helada_sacaca_405efbbe"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_frec_helada_sacaca_405efbbe/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42297
      sha256: "173567f9b58b6c26a48997354fd9c70e5ff698c6cced23f57336899e87320e4b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_frec_helada_sacaca_405efbbe/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 109094
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_frec_helada_sacaca_405efbbe/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41767
      sha256: "93df462753906f668f69ff741315e3eaac46df1023a32134349a0b491d663ad1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frec_helada_sacaca_405efbbe/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frec_helada_sacaca_405efbbe/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frec_helada_sacaca_405efbbe/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.555554, -18.432591, -66.143423, -17.918176]
---

# Frec helada sacaca

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:frec_helada_sacaca_405efbbe`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_frec_helada_sacaca_405efbbe`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_frec_helada_sacaca_405efbbe)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-66.555554, -18.432591, -66.143423, -17.918176]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frec_helada_sacaca_405efbbe/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_frec_helada_sacaca_405efbbe) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_frec_helada_sacaca_405efbbe`).
[^metadata]: Metadatos de geonode:frec_helada_sacaca_405efbbe en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frec_helada_sacaca_405efbbe/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_frec_helada_sacaca_405efbbe/datapackage.json`).
