---
type: "Dataset"
title: "pg_abc_red_vial_fundamental_2024"
description: "pg_abc_red_vial_fundamental_2024"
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
    resource: "https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_abc_red_vial_fundamental_2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_udape_sig_atlas2025_pg_abc_red_vial_fundamental_2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_abc_red_vial_fundamental_2024/metadata.json"
    title: "Metadatos de atlas2025:pg_abc_red_vial_fundamental_2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_abc_red_vial_fundamental_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pg_abc_red_vial_fundamental_2024"
    alt_label:
      - "atlas2025:pg_abc_red_vial_fundamental_2024"
      - "geodatosbolivia_udape_sig_atlas2025_pg_abc_red_vial_fundamental_2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_abc_red_vial_fundamental_2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6871430
      sha256: "f844cd2e767ee6fa41838ab403c971eaf5907139bef7cfe4a533c030e78876f5"
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_abc_red_vial_fundamental_2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16257214
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_abc_red_vial_fundamental_2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 441257
      sha256: "2c02f91c0f434373ed3585431b778bb8c279e096293b0117987e8d4b6c5de575"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_abc_red_vial_fundamental_2024/collection.json"
      format: "application/json"
      publisher:
        name: "SIG UDAPE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_abc_red_vial_fundamental_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "SIG UDAPE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_abc_red_vial_fundamental_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.594864, -22.735425, -57.707988, -10.808227]
---

# pg_abc_red_vial_fundamental_2024

pg_abc_red_vial_fundamental_2024

## Ficha técnica

- **Capa original:** `atlas2025:pg_abc_red_vial_fundamental_2024`[^metadata]
- **Fuente:** [SIG UDAPE](../services/udape_sig.md)
- **Ítem Archive.org:** [`geodatosbolivia_udape_sig_atlas2025_pg_abc_red_vial_fundamental_2024`](https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_abc_red_vial_fundamental_2024)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 316
- **Extensión WGS84:** `[-69.594864, -22.735425, -57.707988, -10.808227]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_abc_red_vial_fundamental_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_udape_sig_atlas2025_pg_abc_red_vial_fundamental_2024) (`https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_abc_red_vial_fundamental_2024`).
[^metadata]: Metadatos de atlas2025:pg_abc_red_vial_fundamental_2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_abc_red_vial_fundamental_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_abc_red_vial_fundamental_2024/datapackage.json`).
