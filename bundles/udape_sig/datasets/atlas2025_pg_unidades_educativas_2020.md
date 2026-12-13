---
type: "Dataset"
title: "pg_Unidades_Educativas_2020"
description: "pg_Unidades_Educativas_2020"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "udape_sig"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_unidades_educativas_2020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_udape_sig_atlas2025_pg_unidades_educativas_2020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_unidades_educativas_2020/metadata.json"
    title: "Metadatos de atlas2025:pg_Unidades_Educativas_2020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_unidades_educativas_2020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pg_Unidades_Educativas_2020"
    alt_label:
      - "atlas2025:pg_Unidades_Educativas_2020"
      - "geodatosbolivia_udape_sig_atlas2025_pg_unidades_educativas_2020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_unidades_educativas_2020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1018735
      sha256: "5c4f7c94371efa5fb8ce856d093cd5135298b6881b0b7f4dc465dcbda5d069d9"
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_unidades_educativas_2020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7194813
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_unidades_educativas_2020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 280020
      sha256: "8f1bc48e35d3c08dc6e4625aeae1efae55ff608d4334b51cf64540759697c531"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/udape_sig.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_unidades_educativas_2020/collection.json"
      format: "application/json"
      publisher:
        name: "SIG UDAPE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_unidades_educativas_2020/datapackage.json"
      format: "application/json"
      publisher:
        name: "SIG UDAPE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_unidades_educativas_2020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.564774, -22.851732, -57.705265, -10.032903]
---

# pg_Unidades_Educativas_2020

pg_Unidades_Educativas_2020

## Ficha técnica

- **Capa original:** `atlas2025:pg_Unidades_Educativas_2020`[^metadata]
- **Fuente:** [SIG UDAPE](../services/udape_sig.md)
- **Ítem Archive.org:** [`geodatosbolivia_udape_sig_atlas2025_pg_unidades_educativas_2020`](https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_unidades_educativas_2020)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17152
- **Extensión WGS84:** `[-69.564774, -22.851732, -57.705265, -10.032903]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_unidades_educativas_2020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_udape_sig_atlas2025_pg_unidades_educativas_2020) (`https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_unidades_educativas_2020`).
[^metadata]: Metadatos de atlas2025:pg_Unidades_Educativas_2020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_unidades_educativas_2020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_unidades_educativas_2020/datapackage.json`).
