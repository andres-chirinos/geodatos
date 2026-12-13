---
type: "Dataset"
title: "pg_radiobase_nov24"
description: "Capa vectorial atlas2025:pg_radiobase_nov24 de SIG UDAPE archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_radiobase_nov24"
    title: "Ítem archivado en Archive.org (geodatosbolivia_udape_sig_atlas2025_pg_radiobase_nov24)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_radiobase_nov24/metadata.json"
    title: "Metadatos de atlas2025:pg_radiobase_nov24 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_radiobase_nov24/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pg_radiobase_nov24"
    alt_label:
      - "atlas2025:pg_radiobase_nov24"
      - "geodatosbolivia_udape_sig_atlas2025_pg_radiobase_nov24"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_radiobase_nov24/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 783048
      sha256: "28f6937d7d48157d9c2e1271dc6df92498aeeb6260bb036ab690e5ca409329bf"
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_radiobase_nov24/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10061242
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_radiobase_nov24/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 241457
      sha256: "77c518f5d821e5d63b8cc00ff8bfb8ad2043108d0b10e7226b0b1c616549ca47"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_radiobase_nov24/collection.json"
      format: "application/json"
      publisher:
        name: "SIG UDAPE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_radiobase_nov24/datapackage.json"
      format: "application/json"
      publisher:
        name: "SIG UDAPE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_radiobase_nov24/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.558806, -22.74006, -57.710529, -10.056955]
---

# pg_radiobase_nov24

Capa vectorial atlas2025:pg_radiobase_nov24 de SIG UDAPE archivada en Archive.org.

## Ficha técnica

- **Capa original:** `atlas2025:pg_radiobase_nov24`[^metadata]
- **Fuente:** [SIG UDAPE](../services/udape_sig.md)
- **Ítem Archive.org:** [`geodatosbolivia_udape_sig_atlas2025_pg_radiobase_nov24`](https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_radiobase_nov24)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20455
- **Extensión WGS84:** `[-69.558806, -22.74006, -57.710529, -10.056955]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_radiobase_nov24/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_udape_sig_atlas2025_pg_radiobase_nov24) (`https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_radiobase_nov24`).
[^metadata]: Metadatos de atlas2025:pg_radiobase_nov24 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_radiobase_nov24/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_radiobase_nov24/datapackage.json`).
