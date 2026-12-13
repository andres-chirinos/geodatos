---
type: "Dataset"
title: "Especies Priorizadas para Bolivia"
description: "Cobertura de la lista de especies priorizadas para Bolivia obtenida del MHN como estrategia de planificación a nivel nacional."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_9_y_10_especies_prioritarias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_9_y_10_especies_prioritarias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_9_y_10_especies_prioritarias/metadata.json"
    title: "Metadatos de geonode:9_y_10_especies_prioritarias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_9_y_10_especies_prioritarias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Especies Priorizadas para Bolivia"
    alt_label:
      - "geonode:9_y_10_especies_prioritarias"
      - "geodatosbolivia_presidencia_geobolivia_geonode_9_y_10_especies_prioritarias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_9_y_10_especies_prioritarias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4974337
      sha256: "4c6f5c980069efac1e5bc0c101303acf0b705f0f1259b14e8b300708f93385a0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_9_y_10_especies_prioritarias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 67447321
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_9_y_10_especies_prioritarias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2307209
      sha256: "34c87a05b94735f0276fd4761c378974a1d9201fb9972fd1c97f915e9dfcc005"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_9_y_10_especies_prioritarias/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_9_y_10_especies_prioritarias/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_9_y_10_especies_prioritarias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454433, -9.669631]
---

# Especies Priorizadas para Bolivia

Cobertura de la lista de especies priorizadas para Bolivia obtenida del MHN como estrategia de planificación a nivel nacional.

## Ficha técnica

- **Capa original:** `geonode:9_y_10_especies_prioritarias`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_9_y_10_especies_prioritarias`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_9_y_10_especies_prioritarias)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:3395`
- **Número de entidades:** 336
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_9_y_10_especies_prioritarias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_9_y_10_especies_prioritarias) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_9_y_10_especies_prioritarias`).
[^metadata]: Metadatos de geonode:9_y_10_especies_prioritarias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_9_y_10_especies_prioritarias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_9_y_10_especies_prioritarias/datapackage.json`).
