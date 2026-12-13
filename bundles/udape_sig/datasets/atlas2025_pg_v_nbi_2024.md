---
type: "Dataset"
title: "pg_v_nbi_2024"
description: "Capa vectorial atlas2025:pg_v_nbi_2024 de SIG UDAPE archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_v_nbi_2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_udape_sig_atlas2025_pg_v_nbi_2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_v_nbi_2024/metadata.json"
    title: "Metadatos de atlas2025:pg_v_nbi_2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_v_nbi_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pg_v_nbi_2024"
    alt_label:
      - "atlas2025:pg_v_nbi_2024"
      - "geodatosbolivia_udape_sig_atlas2025_pg_v_nbi_2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_v_nbi_2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8733596
      sha256: "7c9f389e68f429c47ad49f45361120d5a5476ed4092d8fecceab585bb05aca8d"
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_v_nbi_2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29008434
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_v_nbi_2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1995446
      sha256: "e4264b4472dba967cef0410110b6d51419e2b0e1eeeffc95df1d93e96e244e75"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_v_nbi_2024/collection.json"
      format: "application/json"
      publisher:
        name: "SIG UDAPE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_v_nbi_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "SIG UDAPE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_v_nbi_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# pg_v_nbi_2024

Capa vectorial atlas2025:pg_v_nbi_2024 de SIG UDAPE archivada en Archive.org.

## Ficha técnica

- **Capa original:** `atlas2025:pg_v_nbi_2024`[^metadata]
- **Fuente:** [SIG UDAPE](../services/udape_sig.md)
- **Ítem Archive.org:** [`geodatosbolivia_udape_sig_atlas2025_pg_v_nbi_2024`](https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_v_nbi_2024)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 343
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_v_nbi_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_udape_sig_atlas2025_pg_v_nbi_2024) (`https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_v_nbi_2024`).
[^metadata]: Metadatos de atlas2025:pg_v_nbi_2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_v_nbi_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_v_nbi_2024/datapackage.json`).
