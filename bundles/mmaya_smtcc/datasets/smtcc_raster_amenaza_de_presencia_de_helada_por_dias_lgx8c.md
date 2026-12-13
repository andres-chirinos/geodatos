---
type: "Dataset"
title: "raster_amenaza_de_presencia_de_helada_por_dias_lgx8c"
description: "Capa vectorial smtcc:raster_amenaza_de_presencia_de_helada_por_dias_lgx8c de Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_smtcc"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_presencia_de_helada_por_dias_lgx8c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_presencia_de_helada_por_dias_lgx8c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_presencia_de_helada_por_dias_lgx8c/metadata.json"
    title: "Metadatos de smtcc:raster_amenaza_de_presencia_de_helada_por_dias_lgx8c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_presencia_de_helada_por_dias_lgx8c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "raster_amenaza_de_presencia_de_helada_por_dias_lgx8c"
    alt_label:
      - "smtcc:raster_amenaza_de_presencia_de_helada_por_dias_lgx8c"
      - "geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_presencia_de_helada_por_dias_lgx8c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_presencia_de_helada_por_dias_lgx8c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8439799
      sha256: "ad5e60efc8128b696b3ca9a45d71e5ca5e92ed92e656a121c63c56995a4441fa"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_presencia_de_helada_por_dias_lgx8c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28655826
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_presencia_de_helada_por_dias_lgx8c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2172330
      sha256: "429df98519cf046feeded9a38f42503589f255a11c5778002269db7bd97dbd87"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_smtcc.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_presencia_de_helada_por_dias_lgx8c/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_presencia_de_helada_por_dias_lgx8c/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_presencia_de_helada_por_dias_lgx8c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# raster_amenaza_de_presencia_de_helada_por_dias_lgx8c

Capa vectorial smtcc:raster_amenaza_de_presencia_de_helada_por_dias_lgx8c de Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `smtcc:raster_amenaza_de_presencia_de_helada_por_dias_lgx8c`[^metadata]
- **Fuente:** [Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)](../services/mmaya_smtcc.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_presencia_de_helada_por_dias_lgx8c`](https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_presencia_de_helada_por_dias_lgx8c)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2279
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_presencia_de_helada_por_dias_lgx8c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_presencia_de_helada_por_dias_lgx8c) (`https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_presencia_de_helada_por_dias_lgx8c`).
[^metadata]: Metadatos de smtcc:raster_amenaza_de_presencia_de_helada_por_dias_lgx8c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_presencia_de_helada_por_dias_lgx8c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_presencia_de_helada_por_dias_lgx8c/datapackage.json`).
