---
type: "Dataset"
title: "SUBESTACIONES"
description: "Capa vectorial HENRRY:SUBESTACIONES de Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "aetn_mapas"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_aetn_mapas_henrry_subestaciones"
    title: "Ítem archivado en Archive.org (geodatosbolivia_aetn_mapas_henrry_subestaciones)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_subestaciones/metadata.json"
    title: "Metadatos de HENRRY:SUBESTACIONES en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_subestaciones/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-16T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "SUBESTACIONES"
    alt_label:
      - "HENRRY:SUBESTACIONES"
      - "geodatosbolivia_aetn_mapas_henrry_subestaciones"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_aetn_mapas_henrry_subestaciones/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18490
      sha256: "056f096025be749a584f449fe8660a41cae16851bd9872b1d86babc85052efb1"
    - ref: "https://archive.org/download/geodatosbolivia_aetn_mapas_henrry_subestaciones/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 112577
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/aetn_mapas.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_subestaciones/collection.json"
      format: "application/json"
      publisher:
        name: "Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_subestaciones/datapackage.json"
      format: "application/json"
      publisher:
        name: "Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_subestaciones/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.0341, -22.7214, -57.857, -10.7569]
---

# SUBESTACIONES

Capa vectorial HENRRY:SUBESTACIONES de Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear archivada en Archive.org.

## Ficha técnica

- **Capa original:** `HENRRY:SUBESTACIONES`[^metadata]
- **Fuente:** [Mapas de la Autoridad de Fiscalización de Electricidad y Energía Nuclear](../services/aetn_mapas.md)
- **Ítem Archive.org:** [`geodatosbolivia_aetn_mapas_henrry_subestaciones`](https://archive.org/details/geodatosbolivia_aetn_mapas_henrry_subestaciones)[^archive]
- **Fecha de archivado:** `2026-11-16`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 257
- **Extensión WGS84:** `[-69.0341, -22.7214, -57.857, -10.7569]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_subestaciones/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_aetn_mapas_henrry_subestaciones) (`https://archive.org/details/geodatosbolivia_aetn_mapas_henrry_subestaciones`).
[^metadata]: Metadatos de HENRRY:SUBESTACIONES en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_subestaciones/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/aetn_mapas/henrry_subestaciones/datapackage.json`).
