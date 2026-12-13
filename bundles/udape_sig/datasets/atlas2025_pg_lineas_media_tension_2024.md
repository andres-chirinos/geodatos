---
type: "Dataset"
title: "pg_lineas_media_tension_2024"
description: "Capa vectorial atlas2025:pg_lineas_media_tension_2024 de SIG UDAPE archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_lineas_media_tension_2024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_udape_sig_atlas2025_pg_lineas_media_tension_2024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_lineas_media_tension_2024/metadata.json"
    title: "Metadatos de atlas2025:pg_lineas_media_tension_2024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_lineas_media_tension_2024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pg_lineas_media_tension_2024"
    alt_label:
      - "atlas2025:pg_lineas_media_tension_2024"
      - "geodatosbolivia_udape_sig_atlas2025_pg_lineas_media_tension_2024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_lineas_media_tension_2024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8420946
      sha256: "9f40c02043ae5fff93bec8b24b0352c9d446c15b2073042456aff1244699037b"
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_lineas_media_tension_2024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 120235944
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_lineas_media_tension_2024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1887509
      sha256: "770b083dac0e8e111b546943349088f83726722d3d8f6914f34e2a3752af767f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_lineas_media_tension_2024/collection.json"
      format: "application/json"
      publisher:
        name: "SIG UDAPE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_lineas_media_tension_2024/datapackage.json"
      format: "application/json"
      publisher:
        name: "SIG UDAPE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_lineas_media_tension_2024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.63812, -22.102725, -63.715272, -13.751587]
---

# pg_lineas_media_tension_2024

Capa vectorial atlas2025:pg_lineas_media_tension_2024 de SIG UDAPE archivada en Archive.org.

## Ficha técnica

- **Capa original:** `atlas2025:pg_lineas_media_tension_2024`[^metadata]
- **Fuente:** [SIG UDAPE](../services/udape_sig.md)
- **Ítem Archive.org:** [`geodatosbolivia_udape_sig_atlas2025_pg_lineas_media_tension_2024`](https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_lineas_media_tension_2024)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 224541
- **Extensión WGS84:** `[-68.63812, -22.102725, -63.715272, -13.751587]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_lineas_media_tension_2024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_udape_sig_atlas2025_pg_lineas_media_tension_2024) (`https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_lineas_media_tension_2024`).
[^metadata]: Metadatos de atlas2025:pg_lineas_media_tension_2024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_lineas_media_tension_2024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_lineas_media_tension_2024/datapackage.json`).
