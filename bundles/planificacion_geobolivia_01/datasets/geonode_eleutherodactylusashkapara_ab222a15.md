---
type: "Dataset"
title: "Eleutherodactylusashkapara"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactylusashkapara_ab222a15"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactylusashkapara_ab222a15)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactylusashkapara_ab222a15/metadata.json"
    title: "Metadatos de geonode:eleutherodactylusashkapara_ab222a15 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactylusashkapara_ab222a15/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Eleutherodactylusashkapara"
    alt_label:
      - "geonode:eleutherodactylusashkapara_ab222a15"
      - "geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactylusashkapara_ab222a15"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactylusashkapara_ab222a15/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3201
      sha256: "08e423531480daa8d76b709764923e7c53ce884ae84dcd73a181794e542b92e2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactylusashkapara_ab222a15/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10828
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactylusashkapara_ab222a15/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22369
      sha256: "acc944faa885b51940deeea736b5ac33af91413debec26dfb1bc668031863806"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactylusashkapara_ab222a15/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactylusashkapara_ab222a15/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactylusashkapara_ab222a15/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.666661, -17.199998, -65.541661, -17.033331]
---

# Eleutherodactylusashkapara

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:eleutherodactylusashkapara_ab222a15`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactylusashkapara_ab222a15`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactylusashkapara_ab222a15)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-65.666661, -17.199998, -65.541661, -17.033331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactylusashkapara_ab222a15/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactylusashkapara_ab222a15) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_eleutherodactylusashkapara_ab222a15`).
[^metadata]: Metadatos de geonode:eleutherodactylusashkapara_ab222a15 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactylusashkapara_ab222a15/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eleutherodactylusashkapara_ab222a15/datapackage.json`).
