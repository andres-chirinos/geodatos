---
type: "Dataset"
title: "Vuln suelo tiwanaku"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_tiwanaku_e3a60af4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_tiwanaku_e3a60af4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_tiwanaku_e3a60af4/metadata.json"
    title: "Metadatos de geonode:vuln_suelo_tiwanaku_e3a60af4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_tiwanaku_e3a60af4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vuln suelo tiwanaku"
    alt_label:
      - "geonode:vuln_suelo_tiwanaku_e3a60af4"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_tiwanaku_e3a60af4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_tiwanaku_e3a60af4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16455
      sha256: "ddc82de2c6b50b0f3212d80c725ba8c9737a870f717a0f686468cb12133a12f8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_tiwanaku_e3a60af4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32023
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_tiwanaku_e3a60af4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 82184
      sha256: "1d171f71ff62828fb138266d286b57957f1763099ce350877aec45c65d7efe8e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_tiwanaku_e3a60af4/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_tiwanaku_e3a60af4/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_tiwanaku_e3a60af4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.856092, -16.68493, -68.587774, -16.417277]
---

# Vuln suelo tiwanaku

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:vuln_suelo_tiwanaku_e3a60af4`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_tiwanaku_e3a60af4`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_tiwanaku_e3a60af4)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-68.856092, -16.68493, -68.587774, -16.417277]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_tiwanaku_e3a60af4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_tiwanaku_e3a60af4) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_tiwanaku_e3a60af4`).
[^metadata]: Metadatos de geonode:vuln_suelo_tiwanaku_e3a60af4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_tiwanaku_e3a60af4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_tiwanaku_e3a60af4/datapackage.json`).
