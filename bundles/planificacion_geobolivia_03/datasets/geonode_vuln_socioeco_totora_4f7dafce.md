---
type: "Dataset"
title: "Vuln socioeco totora"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_socioeco_totora_4f7dafce"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_socioeco_totora_4f7dafce)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_socioeco_totora_4f7dafce/metadata.json"
    title: "Metadatos de geonode:vuln_socioeco_totora_4f7dafce en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_socioeco_totora_4f7dafce/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vuln socioeco totora"
    alt_label:
      - "geonode:vuln_socioeco_totora_4f7dafce"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vuln_socioeco_totora_4f7dafce"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_socioeco_totora_4f7dafce/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 62927
      sha256: "67ab5aa0d71b228c097df230b9ca663c3aaddf6127edf037a44d41491e1626e1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_socioeco_totora_4f7dafce/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 191936
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_socioeco_totora_4f7dafce/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46304
      sha256: "7d17d85f942902036638e495f2afb0d5d0081a48a66c859ccbab85f6927c5a2d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_socioeco_totora_4f7dafce/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_socioeco_totora_4f7dafce/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_socioeco_totora_4f7dafce/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.353195, -18.070694, -67.938401, -17.612729]
---

# Vuln socioeco totora

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:vuln_socioeco_totora_4f7dafce`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vuln_socioeco_totora_4f7dafce`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_socioeco_totora_4f7dafce)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.353195, -18.070694, -67.938401, -17.612729]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_socioeco_totora_4f7dafce/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_socioeco_totora_4f7dafce) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_socioeco_totora_4f7dafce`).
[^metadata]: Metadatos de geonode:vuln_socioeco_totora_4f7dafce en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_socioeco_totora_4f7dafce/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_socioeco_totora_4f7dafce/datapackage.json`).
