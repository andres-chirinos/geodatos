---
type: "Dataset"
title: "GEOLÓGICO_ESTRUCTURAL"
description: "Capa vectorial cobertura_250K:GEOLÓGICO_ESTRUCTURAL de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_cobertura_250k_geol_gico_estructural"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_cobertura_250k_geol_gico_estructural)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_geol_gico_estructural/metadata.json"
    title: "Metadatos de cobertura_250K:GEOLÓGICO_ESTRUCTURAL en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_geol_gico_estructural/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "GEOLÓGICO_ESTRUCTURAL"
    alt_label:
      - "cobertura_250K:GEOLÓGICO_ESTRUCTURAL"
      - "geodatosbolivia_sergeomin_idesig_cobertura_250k_geol_gico_estructural"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_cobertura_250k_geol_gico_estructural/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1056251
      sha256: "4f9b236ca0e26c19835963213868f49f130283f82c327071368b61f1cf59071e"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_cobertura_250k_geol_gico_estructural/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2358910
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_geol_gico_estructural/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_geol_gico_estructural/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_geol_gico_estructural/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454433, -9.669633]
---

# GEOLÓGICO_ESTRUCTURAL

Capa vectorial cobertura_250K:GEOLÓGICO_ESTRUCTURAL de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `cobertura_250K:GEOLÓGICO_ESTRUCTURAL`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_cobertura_250k_geol_gico_estructural`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_cobertura_250k_geol_gico_estructural)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 73
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_geol_gico_estructural/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_cobertura_250k_geol_gico_estructural) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_cobertura_250k_geol_gico_estructural`).
[^metadata]: Metadatos de cobertura_250K:GEOLÓGICO_ESTRUCTURAL en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_geol_gico_estructural/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_geol_gico_estructural/datapackage.json`).
