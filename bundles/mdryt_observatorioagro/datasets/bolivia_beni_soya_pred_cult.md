---
type: "Dataset"
title: "BENI_SOYA_PRED_CULT"
description: "Capa vectorial bolivia:BENI_SOYA_PRED_CULT de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_beni_soya_pred_cult"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_beni_soya_pred_cult)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_soya_pred_cult/metadata.json"
    title: "Metadatos de bolivia:BENI_SOYA_PRED_CULT en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_soya_pred_cult/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BENI_SOYA_PRED_CULT"
    alt_label:
      - "bolivia:BENI_SOYA_PRED_CULT"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_beni_soya_pred_cult"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_beni_soya_pred_cult/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1581053
      sha256: "a5674b36d9eef61bc6dc44d591beb579d4841947db8f52c18bde3d8cac9d3f6f"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_beni_soya_pred_cult/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3298014
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_beni_soya_pred_cult/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 228850
      sha256: "c78cd38c3387d367f8db9494f204b136a3bf317dd0574f4e3b985e893dd99824"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_soya_pred_cult/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_soya_pred_cult/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_soya_pred_cult/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.658308, -15.919996, -63.384679, -14.287737]
---

# BENI_SOYA_PRED_CULT

Capa vectorial bolivia:BENI_SOYA_PRED_CULT de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:BENI_SOYA_PRED_CULT`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_beni_soya_pred_cult`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_beni_soya_pred_cult)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 749
- **Extensión WGS84:** `[-64.658308, -15.919996, -63.384679, -14.287737]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_soya_pred_cult/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_beni_soya_pred_cult) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_beni_soya_pred_cult`).
[^metadata]: Metadatos de bolivia:BENI_SOYA_PRED_CULT en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_soya_pred_cult/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_soya_pred_cult/datapackage.json`).
