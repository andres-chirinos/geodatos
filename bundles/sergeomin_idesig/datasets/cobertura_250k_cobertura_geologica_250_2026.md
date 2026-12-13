---
type: "Dataset"
title: "cobertura_geologica_250_2026"
description: "Capa vectorial cobertura_250K:cobertura_geologica_250_2026 de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_cobertura_250k_cobertura_geologica_250_2026"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_cobertura_250k_cobertura_geologica_250_2026)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_cobertura_geologica_250_2026/metadata.json"
    title: "Metadatos de cobertura_250K:cobertura_geologica_250_2026 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_cobertura_geologica_250_2026/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cobertura_geologica_250_2026"
    alt_label:
      - "cobertura_250K:cobertura_geologica_250_2026"
      - "geodatosbolivia_sergeomin_idesig_cobertura_250k_cobertura_geologica_250_2026"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_cobertura_250k_cobertura_geologica_250_2026/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4785393
      sha256: "0acaf3e11e87e73c5c5daba87a3abfd3026643720320adbea7f542d9ffc9a7be"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_cobertura_250k_cobertura_geologica_250_2026/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12134935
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_cobertura_geologica_250_2026/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_cobertura_geologica_250_2026/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_cobertura_geologica_250_2026/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.666918]
---

# cobertura_geologica_250_2026

Capa vectorial cobertura_250K:cobertura_geologica_250_2026 de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `cobertura_250K:cobertura_geologica_250_2026`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_cobertura_250k_cobertura_geologica_250_2026`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_cobertura_250k_cobertura_geologica_250_2026)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 74
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.666918]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_cobertura_geologica_250_2026/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_cobertura_250k_cobertura_geologica_250_2026) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_cobertura_250k_cobertura_geologica_250_2026`).
[^metadata]: Metadatos de cobertura_250K:cobertura_geologica_250_2026 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_cobertura_geologica_250_2026/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_cobertura_geologica_250_2026/datapackage.json`).
