---
type: "Dataset"
title: "COBERTURA_100K"
description: "Capa vectorial ws_importacion:COBERTURA_100K_old de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_ws_importacion_cobertura_100k_old"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_ws_importacion_cobertura_100k_old)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_importacion_cobertura_100k_old/metadata.json"
    title: "Metadatos de ws_importacion:COBERTURA_100K_old en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_importacion_cobertura_100k_old/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "COBERTURA_100K"
    alt_label:
      - "ws_importacion:COBERTURA_100K_old"
      - "geodatosbolivia_sergeomin_idesig_ws_importacion_cobertura_100k_old"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_ws_importacion_cobertura_100k_old/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1061287
      sha256: "db0e3138731d336f61d134cd0292beb85f8cb5331dc5394d6473e8e5ae003581"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_ws_importacion_cobertura_100k_old/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2571961
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/sergeomin_idesig.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_importacion_cobertura_100k_old/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_importacion_cobertura_100k_old/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_importacion_cobertura_100k_old/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454433, -9.669633]
---

# COBERTURA_100K

Capa vectorial ws_importacion:COBERTURA_100K_old de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ws_importacion:COBERTURA_100K_old`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_ws_importacion_cobertura_100k_old`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_ws_importacion_cobertura_100k_old)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 573
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_importacion_cobertura_100k_old/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_ws_importacion_cobertura_100k_old) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_ws_importacion_cobertura_100k_old`).
[^metadata]: Metadatos de ws_importacion:COBERTURA_100K_old en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_importacion_cobertura_100k_old/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_importacion_cobertura_100k_old/datapackage.json`).
