---
type: "Dataset"
title: "BENI_MAIZ_PRED_CULT"
description: "Capa vectorial bolivia:BENI_MAIZ_PRED_CULT de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_beni_maiz_pred_cult"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_beni_maiz_pred_cult)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_maiz_pred_cult/metadata.json"
    title: "Metadatos de bolivia:BENI_MAIZ_PRED_CULT en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_maiz_pred_cult/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BENI_MAIZ_PRED_CULT"
    alt_label:
      - "bolivia:BENI_MAIZ_PRED_CULT"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_beni_maiz_pred_cult"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_beni_maiz_pred_cult/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2570329
      sha256: "7bcf022354dd4a8658665ae604b8e96b8d3148866a00bc23059ab9107401a460"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_beni_maiz_pred_cult/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5273949
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_beni_maiz_pred_cult/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 327858
      sha256: "edcfbf8278a27bd9a3d23cbc69835f9dc7e5cc95a6a213fd6f778d6aaf429281"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_maiz_pred_cult/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_maiz_pred_cult/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_maiz_pred_cult/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.707489, -15.934107, -63.380819, -14.054495]
---

# BENI_MAIZ_PRED_CULT

Capa vectorial bolivia:BENI_MAIZ_PRED_CULT de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:BENI_MAIZ_PRED_CULT`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_beni_maiz_pred_cult`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_beni_maiz_pred_cult)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 972
- **Extensión WGS84:** `[-64.707489, -15.934107, -63.380819, -14.054495]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_maiz_pred_cult/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_beni_maiz_pred_cult) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_beni_maiz_pred_cult`).
[^metadata]: Metadatos de bolivia:BENI_MAIZ_PRED_CULT en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_maiz_pred_cult/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_beni_maiz_pred_cult/datapackage.json`).
