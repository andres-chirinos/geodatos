---
type: "Dataset"
title: "APROVECHAMIENTO_FORRAJERO"
description: "Capa vectorial ppbr:APROVECHAMIENTO_FORRAJERO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mdryt_observatorioagro"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_aprovechamiento_forrajero"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_aprovechamiento_forrajero)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_aprovechamiento_forrajero/metadata.json"
    title: "Metadatos de ppbr:APROVECHAMIENTO_FORRAJERO en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_aprovechamiento_forrajero/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "APROVECHAMIENTO_FORRAJERO"
    alt_label:
      - "ppbr:APROVECHAMIENTO_FORRAJERO"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_aprovechamiento_forrajero"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_aprovechamiento_forrajero/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2057162
      sha256: "bd79e1173616bdf641104a92ecb2d3b064e12b1e1b15169e01df7ce7f2d8c6b7"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_aprovechamiento_forrajero/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4634054
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_aprovechamiento_forrajero/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 210353
      sha256: "6bc83bc376b02de3ed637e6f1b76213e0aa7412c5f3b3c7a105e573e83727798"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mdryt_observatorioagro.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_aprovechamiento_forrajero/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_aprovechamiento_forrajero/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_aprovechamiento_forrajero/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.185083, -19.861831, -66.113334, -15.410384]
---

# APROVECHAMIENTO_FORRAJERO

Capa vectorial ppbr:APROVECHAMIENTO_FORRAJERO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:APROVECHAMIENTO_FORRAJERO`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_aprovechamiento_forrajero`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_aprovechamiento_forrajero)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 75
- **Extensión WGS84:** `[-69.185083, -19.861831, -66.113334, -15.410384]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_aprovechamiento_forrajero/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_aprovechamiento_forrajero) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_aprovechamiento_forrajero`).
[^metadata]: Metadatos de ppbr:APROVECHAMIENTO_FORRAJERO en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_aprovechamiento_forrajero/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_aprovechamiento_forrajero/datapackage.json`).
