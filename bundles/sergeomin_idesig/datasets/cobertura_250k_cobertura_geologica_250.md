---
type: "Dataset"
title: "cobertura_geologica_250"
description: "Capa vectorial cobertura_250K:cobertura_geologica_250 de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_cobertura_250k_cobertura_geologica_250"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_cobertura_250k_cobertura_geologica_250)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_cobertura_geologica_250/metadata.json"
    title: "Metadatos de cobertura_250K:cobertura_geologica_250 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_cobertura_geologica_250/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cobertura_geologica_250"
    alt_label:
      - "cobertura_250K:cobertura_geologica_250"
      - "geodatosbolivia_sergeomin_idesig_cobertura_250k_cobertura_geologica_250"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_cobertura_250k_cobertura_geologica_250/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1057469
      sha256: "37cfada019ecb166ddf9bb1cc7bb78ab26d37beb02de85423987bf260e2bddaf"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_cobertura_250k_cobertura_geologica_250/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2361408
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_cobertura_geologica_250/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_cobertura_geologica_250/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_cobertura_geologica_250/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454433, -9.669633]
---

# cobertura_geologica_250

Capa vectorial cobertura_250K:cobertura_geologica_250 de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `cobertura_250K:cobertura_geologica_250`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_cobertura_250k_cobertura_geologica_250`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_cobertura_250k_cobertura_geologica_250)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 73
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_cobertura_geologica_250/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_cobertura_250k_cobertura_geologica_250) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_cobertura_250k_cobertura_geologica_250`).
[^metadata]: Metadatos de cobertura_250K:cobertura_geologica_250 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_cobertura_geologica_250/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/cobertura_250k_cobertura_geologica_250/datapackage.json`).
