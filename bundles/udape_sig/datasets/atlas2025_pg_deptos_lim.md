---
type: "Dataset"
title: "pg_deptos_lim"
description: "pg_deptos_lim"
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
    resource: "https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_deptos_lim"
    title: "Ítem archivado en Archive.org (geodatosbolivia_udape_sig_atlas2025_pg_deptos_lim)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_deptos_lim/metadata.json"
    title: "Metadatos de atlas2025:pg_deptos_lim en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_deptos_lim/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pg_deptos_lim"
    alt_label:
      - "atlas2025:pg_deptos_lim"
      - "geodatosbolivia_udape_sig_atlas2025_pg_deptos_lim"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_deptos_lim/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2906361
      sha256: "840f04d8937d48bc9c48ee3318167ad3a9a9454d69dbb5888252c5733c61144c"
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_deptos_lim/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8942907
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_deptos_lim/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 384789
      sha256: "461df4deb6207b5fcd7c455f5bf7fdd2032867b4f32304694c4c659804c61231"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_deptos_lim/collection.json"
      format: "application/json"
      publisher:
        name: "SIG UDAPE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_deptos_lim/datapackage.json"
      format: "application/json"
      publisher:
        name: "SIG UDAPE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_deptos_lim/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# pg_deptos_lim

pg_deptos_lim

## Ficha técnica

- **Capa original:** `atlas2025:pg_deptos_lim`[^metadata]
- **Fuente:** [SIG UDAPE](../services/udape_sig.md)
- **Ítem Archive.org:** [`geodatosbolivia_udape_sig_atlas2025_pg_deptos_lim`](https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_deptos_lim)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_deptos_lim/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_udape_sig_atlas2025_pg_deptos_lim) (`https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_deptos_lim`).
[^metadata]: Metadatos de atlas2025:pg_deptos_lim en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_deptos_lim/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_deptos_lim/datapackage.json`).
