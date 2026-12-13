---
type: "Dataset"
title: "Vuln suelo charana"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_charana_9b88e5f6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_charana_9b88e5f6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_charana_9b88e5f6/metadata.json"
    title: "Metadatos de geonode:vuln_suelo_charana_9b88e5f6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_charana_9b88e5f6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vuln suelo charana"
    alt_label:
      - "geonode:vuln_suelo_charana_9b88e5f6"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_charana_9b88e5f6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_charana_9b88e5f6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 46847
      sha256: "5f14e7857925497d3f6343d0cf0a1d021639f4203593f0e75851261db513a1a8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_charana_9b88e5f6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 126861
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_charana_9b88e5f6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 65682
      sha256: "c2e88e8f6ed6f97d039cd5698bb28a970452f8387f2315bd656522c753487c38"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_charana_9b88e5f6/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_charana_9b88e5f6/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_charana_9b88e5f6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.467962, -18.03481, -68.766576, -17.299998]
---

# Vuln suelo charana

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:vuln_suelo_charana_9b88e5f6`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_charana_9b88e5f6`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_charana_9b88e5f6)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-69.467962, -18.03481, -68.766576, -17.299998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_charana_9b88e5f6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_charana_9b88e5f6) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vuln_suelo_charana_9b88e5f6`).
[^metadata]: Metadatos de geonode:vuln_suelo_charana_9b88e5f6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_charana_9b88e5f6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vuln_suelo_charana_9b88e5f6/datapackage.json`).
