---
type: "Dataset"
title: "COBERTURA_100K"
description: "Capa vectorial cobertura_100K:COBERTURA_100K de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_cobertura_100k_cobertura_100k"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_cobertura_100k_cobertura_100k)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_100k_cobertura_100k/metadata.json"
    title: "Metadatos de cobertura_100K:COBERTURA_100K en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_100k_cobertura_100k/datapackage.json"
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
      - "cobertura_100K:COBERTURA_100K"
      - "geodatosbolivia_sergeomin_idesig_cobertura_100k_cobertura_100k"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_cobertura_100k_cobertura_100k/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1061250
      sha256: "0fada75de1cce37fb21318d05b3394b0b69fa9bcf817260d70c4a48c55d307ce"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_cobertura_100k_cobertura_100k/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2569669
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_100k_cobertura_100k/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_100k_cobertura_100k/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_100k_cobertura_100k/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454433, -9.669633]
---

# COBERTURA_100K

Capa vectorial cobertura_100K:COBERTURA_100K de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `cobertura_100K:COBERTURA_100K`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_cobertura_100k_cobertura_100k`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_cobertura_100k_cobertura_100k)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 573
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_100k_cobertura_100k/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_cobertura_100k_cobertura_100k) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_cobertura_100k_cobertura_100k`).
[^metadata]: Metadatos de cobertura_100K:COBERTURA_100K en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_100k_cobertura_100k/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_100k_cobertura_100k/datapackage.json`).
