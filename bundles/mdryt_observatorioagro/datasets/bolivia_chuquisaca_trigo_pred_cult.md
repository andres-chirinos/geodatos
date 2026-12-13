---
type: "Dataset"
title: "CHUQUISACA_TRIGO_PRED_CULT"
description: "Capa vectorial bolivia:CHUQUISACA_TRIGO_PRED_CULT de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_trigo_pred_cult"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_trigo_pred_cult)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_trigo_pred_cult/metadata.json"
    title: "Metadatos de bolivia:CHUQUISACA_TRIGO_PRED_CULT en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_trigo_pred_cult/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CHUQUISACA_TRIGO_PRED_CULT"
    alt_label:
      - "bolivia:CHUQUISACA_TRIGO_PRED_CULT"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_trigo_pred_cult"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_trigo_pred_cult/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 120157178
      sha256: "9fb60c6d5a5bfbde322382bb0e70e41f15a41914eeab2947d49e28fca8516acd"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_trigo_pred_cult/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 257710610
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_trigo_pred_cult/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18400832
      sha256: "40821332ef7bf504dbeae7c64844849b482091a068c264e6b08579effb7f0c7f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_trigo_pred_cult/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_trigo_pred_cult/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_trigo_pred_cult/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.685699, -20.929068, -63.976327, -18.349479]
---

# CHUQUISACA_TRIGO_PRED_CULT

Capa vectorial bolivia:CHUQUISACA_TRIGO_PRED_CULT de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:CHUQUISACA_TRIGO_PRED_CULT`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_trigo_pred_cult`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_trigo_pred_cult)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 32490
- **Extensión WGS84:** `[-65.685699, -20.929068, -63.976327, -18.349479]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_trigo_pred_cult/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_trigo_pred_cult) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_trigo_pred_cult`).
[^metadata]: Metadatos de bolivia:CHUQUISACA_TRIGO_PRED_CULT en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_trigo_pred_cult/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_trigo_pred_cult/datapackage.json`).
