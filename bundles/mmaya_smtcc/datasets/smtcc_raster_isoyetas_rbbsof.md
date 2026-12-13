---
type: "Dataset"
title: "raster_isoyetas_rbbsof"
description: "Capa vectorial smtcc:raster_isoyetas_rbbsof de Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_isoyetas_rbbsof"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_smtcc_smtcc_raster_isoyetas_rbbsof)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_isoyetas_rbbsof/metadata.json"
    title: "Metadatos de smtcc:raster_isoyetas_rbbsof en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_isoyetas_rbbsof/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "raster_isoyetas_rbbsof"
    alt_label:
      - "smtcc:raster_isoyetas_rbbsof"
      - "geodatosbolivia_mmaya_smtcc_smtcc_raster_isoyetas_rbbsof"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_isoyetas_rbbsof/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 227904
      sha256: "bca93260b90312a6db3d90cb285ddd93b4c7a38706b0d24e5b42f1c3a702ab38"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_isoyetas_rbbsof/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 620082
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_isoyetas_rbbsof/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 117899
      sha256: "044c4be64e7068c81ea67dc92165828a33cee51b17467fe047264c2a20a466be"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_isoyetas_rbbsof/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_isoyetas_rbbsof/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_isoyetas_rbbsof/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.569921, -22.601835, -57.620172, -10.469232]
---

# raster_isoyetas_rbbsof

Capa vectorial smtcc:raster_isoyetas_rbbsof de Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `smtcc:raster_isoyetas_rbbsof`[^metadata]
- **Fuente:** [Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)](../services/mmaya_smtcc.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_smtcc_smtcc_raster_isoyetas_rbbsof`](https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_isoyetas_rbbsof)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1015
- **Extensión WGS84:** `[-69.569921, -22.601835, -57.620172, -10.469232]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_isoyetas_rbbsof/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_smtcc_smtcc_raster_isoyetas_rbbsof) (`https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_isoyetas_rbbsof`).
[^metadata]: Metadatos de smtcc:raster_isoyetas_rbbsof en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_isoyetas_rbbsof/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_isoyetas_rbbsof/datapackage.json`).
