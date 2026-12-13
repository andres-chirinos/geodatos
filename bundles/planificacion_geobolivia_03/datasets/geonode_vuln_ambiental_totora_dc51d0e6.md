---
type: "Dataset"
title: "Vuln ambiental totora"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_ambiental_totora_dc51d0e6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_ambiental_totora_dc51d0e6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_ambiental_totora_dc51d0e6/metadata.json"
    title: "Metadatos de geonode:vuln_ambiental_totora_dc51d0e6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_ambiental_totora_dc51d0e6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vuln ambiental totora"
    alt_label:
      - "geonode:vuln_ambiental_totora_dc51d0e6"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vuln_ambiental_totora_dc51d0e6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_ambiental_totora_dc51d0e6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 72398
      sha256: "15ed87bb7a2157bd31645cb864e32b9a5c002e29002627a0cc92f98fb99d17fd"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_ambiental_totora_dc51d0e6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 225930
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_ambiental_totora_dc51d0e6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 82289
      sha256: "ab6b0fb40c26c75ca52ed6e03f7826960cd30f4be0ef5369af215f5d671ad53e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_ambiental_totora_dc51d0e6/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_ambiental_totora_dc51d0e6/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_ambiental_totora_dc51d0e6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.353195, -18.071217, -67.938219, -17.611892]
---

# Vuln ambiental totora

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:vuln_ambiental_totora_dc51d0e6`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vuln_ambiental_totora_dc51d0e6`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_ambiental_totora_dc51d0e6)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 60
- **Extensión WGS84:** `[-68.353195, -18.071217, -67.938219, -17.611892]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_ambiental_totora_dc51d0e6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_ambiental_totora_dc51d0e6) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_ambiental_totora_dc51d0e6`).
[^metadata]: Metadatos de geonode:vuln_ambiental_totora_dc51d0e6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_ambiental_totora_dc51d0e6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_ambiental_totora_dc51d0e6/datapackage.json`).
