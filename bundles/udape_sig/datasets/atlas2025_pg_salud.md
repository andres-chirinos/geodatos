---
type: "Dataset"
title: "pg_salud"
description: "pg_salud"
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
    resource: "https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_salud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_udape_sig_atlas2025_pg_salud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_salud/metadata.json"
    title: "Metadatos de atlas2025:pg_salud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_salud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pg_salud"
    alt_label:
      - "atlas2025:pg_salud"
      - "geodatosbolivia_udape_sig_atlas2025_pg_salud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_salud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 260436
      sha256: "61a5f816056e10a8bf11e69f15fef6fc4609367b91165dc85bb018e6ebe26581"
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_salud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2230466
    - ref: "https://archive.org/download/geodatosbolivia_udape_sig_atlas2025_pg_salud/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 108816
      sha256: "30380195562407346c817a8b1383b9f912dacfced693d93e88abcd4d0f2007bd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_salud/collection.json"
      format: "application/json"
      publisher:
        name: "SIG UDAPE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_salud/datapackage.json"
      format: "application/json"
      publisher:
        name: "SIG UDAPE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_salud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.564326, -22.851448, -57.712307, -9.704484]
---

# pg_salud

pg_salud

## Ficha técnica

- **Capa original:** `atlas2025:pg_salud`[^metadata]
- **Fuente:** [SIG UDAPE](../services/udape_sig.md)
- **Ítem Archive.org:** [`geodatosbolivia_udape_sig_atlas2025_pg_salud`](https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_salud)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3205
- **Extensión WGS84:** `[-69.564326, -22.851448, -57.712307, -9.704484]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_salud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_udape_sig_atlas2025_pg_salud) (`https://archive.org/details/geodatosbolivia_udape_sig_atlas2025_pg_salud`).
[^metadata]: Metadatos de atlas2025:pg_salud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_salud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/udape_sig/atlas2025_pg_salud/datapackage.json`).
