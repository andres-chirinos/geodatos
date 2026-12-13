---
type: "Dataset"
title: "muestras_de_agua_2026_1"
description: "Capa vectorial ws_cda:muestras_de_agua_2026_1 de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_ws_cda_muestras_de_agua_2026_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_ws_cda_muestras_de_agua_2026_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_cda_muestras_de_agua_2026_1/metadata.json"
    title: "Metadatos de ws_cda:muestras_de_agua_2026_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_cda_muestras_de_agua_2026_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "muestras_de_agua_2026_1"
    alt_label:
      - "ws_cda:muestras_de_agua_2026_1"
      - "geodatosbolivia_sergeomin_idesig_ws_cda_muestras_de_agua_2026_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_ws_cda_muestras_de_agua_2026_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 66302
      sha256: "2ee800126f16034760d167803418f2caabc8f3fb8e45eaa8c39f0a01fffa1078"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_ws_cda_muestras_de_agua_2026_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 364658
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_cda_muestras_de_agua_2026_1/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_cda_muestras_de_agua_2026_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_cda_muestras_de_agua_2026_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.495574, -22.856598, -63.330941, -14.711407]
---

# muestras_de_agua_2026_1

Capa vectorial ws_cda:muestras_de_agua_2026_1 de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ws_cda:muestras_de_agua_2026_1`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_ws_cda_muestras_de_agua_2026_1`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_ws_cda_muestras_de_agua_2026_1)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1050
- **Extensión WGS84:** `[-69.495574, -22.856598, -63.330941, -14.711407]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_cda_muestras_de_agua_2026_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_ws_cda_muestras_de_agua_2026_1) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_ws_cda_muestras_de_agua_2026_1`).
[^metadata]: Metadatos de ws_cda:muestras_de_agua_2026_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_cda_muestras_de_agua_2026_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_cda_muestras_de_agua_2026_1/datapackage.json`).
