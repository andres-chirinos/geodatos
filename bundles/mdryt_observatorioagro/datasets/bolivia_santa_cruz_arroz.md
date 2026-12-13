---
type: "Dataset"
title: "SANTA_CRUZ_ARROZ"
description: "Capa vectorial bolivia:SANTA_CRUZ_ARROZ de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_arroz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_arroz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_arroz/metadata.json"
    title: "Metadatos de bolivia:SANTA_CRUZ_ARROZ en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_arroz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "SANTA_CRUZ_ARROZ"
    alt_label:
      - "bolivia:SANTA_CRUZ_ARROZ"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_arroz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_arroz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27711330
      sha256: "7f53a0b49b0e8f0f523083e84ba59f694a1a54540baf2eacc86da6ec5d11e21f"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_arroz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 93404993
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_arroz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7552758
      sha256: "c9004a6dcd1178246d1736d54293ff3707b2e57c4a9f1abb6de37dca21930c15"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_arroz/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_arroz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_arroz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.300689, -17.59081, -62.743999, -15.003482]
---

# SANTA_CRUZ_ARROZ

Capa vectorial bolivia:SANTA_CRUZ_ARROZ de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:SANTA_CRUZ_ARROZ`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_arroz`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_arroz)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 7143
- **Extensión WGS84:** `[-64.300689, -17.59081, -62.743999, -15.003482]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_arroz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_arroz) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_santa_cruz_arroz`).
[^metadata]: Metadatos de bolivia:SANTA_CRUZ_ARROZ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_arroz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_santa_cruz_arroz/datapackage.json`).
