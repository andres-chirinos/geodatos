---
type: "Dataset"
title: "Bolivia noche"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_fc78c067"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_fc78c067)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_fc78c067/metadata.json"
    title: "Metadatos de geonode:bolivia_noche_fc78c067 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_fc78c067/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Bolivia noche"
    alt_label:
      - "geonode:bolivia_noche_fc78c067"
      - "geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_fc78c067"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_fc78c067/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 572670
      sha256: "6d3c7bd203b006144725e0d1b417874ee951198a8f3c066a9b96c315377724f8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_fc78c067/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2898306
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_fc78c067/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 322862
      sha256: "62226dc434f862b7f59d59b8a259331da3b3e436a9d827e1a391ceb1d09ef6ab"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_fc78c067/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_fc78c067/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_fc78c067/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574807, -22.807501, -57.598453, -9.703248]
---

# Bolivia noche

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:bolivia_noche_fc78c067`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_fc78c067`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_fc78c067)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7049
- **Extensión WGS84:** `[-69.574807, -22.807501, -57.598453, -9.703248]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_fc78c067/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_fc78c067) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bolivia_noche_fc78c067`).
[^metadata]: Metadatos de geonode:bolivia_noche_fc78c067 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_fc78c067/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bolivia_noche_fc78c067/datapackage.json`).
