---
type: "Dataset"
title: "Huertos Escolares"
description: "Huertos Escolares"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_huertosescolares"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_huertosescolares)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_huertosescolares/metadata.json"
    title: "Metadatos de sit:huertosescolares en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_huertosescolares/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Huertos Escolares"
    alt_label:
      - "sit:huertosescolares"
      - "geodatosbolivia_lapaz_sit_alt_sit_huertosescolares"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_huertosescolares/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8775
      sha256: "40d63a9b3f7f0dec35f1940dcfbf1d2a996d116c1e0525a840010aed73096b0a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_huertosescolares/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24244
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_huertosescolares/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22851
      sha256: "c717f1325145a1a59d869d379a00725b632166b57d40a0f77d1ecd87a7d78d9a"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_huertosescolares/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_huertosescolares/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_huertosescolares/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.16129, -16.558136, -67.95747, -16.173893]
---

# Huertos Escolares

Huertos Escolares

## Ficha técnica

- **Capa original:** `sit:huertosescolares`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_huertosescolares`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_huertosescolares)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 56
- **Extensión WGS84:** `[-68.16129, -16.558136, -67.95747, -16.173893]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_huertosescolares/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_huertosescolares) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_huertosescolares`).
[^metadata]: Metadatos de sit:huertosescolares en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_huertosescolares/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_huertosescolares/datapackage.json`).
