---
type: "Dataset"
title: "rios_principales_wgs_84"
description: "Capa vectorial bolivia:rios_principales_wgs_84 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_rios_principales_wgs_84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_rios_principales_wgs_84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_rios_principales_wgs_84/metadata.json"
    title: "Metadatos de bolivia:rios_principales_wgs_84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_rios_principales_wgs_84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "rios_principales_wgs_84"
    alt_label:
      - "bolivia:rios_principales_wgs_84"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_rios_principales_wgs_84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_rios_principales_wgs_84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2264468
      sha256: "c3f557d9bab7c06edbef0012ba6ad999776c142cfd6bc2a9b6d82947ce5398ab"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_rios_principales_wgs_84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4928237
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_rios_principales_wgs_84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 340140
      sha256: "5f403dc855d40366974b27a6f661b7eeb51a97614547694626b73400b6238345"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_rios_principales_wgs_84/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_rios_principales_wgs_84/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_rios_principales_wgs_84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.572349, -22.90803, -57.221811, -9.654608]
---

# rios_principales_wgs_84

Capa vectorial bolivia:rios_principales_wgs_84 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:rios_principales_wgs_84`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_rios_principales_wgs_84`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_rios_principales_wgs_84)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 818
- **Extensión WGS84:** `[-69.572349, -22.90803, -57.221811, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_rios_principales_wgs_84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_rios_principales_wgs_84) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_rios_principales_wgs_84`).
[^metadata]: Metadatos de bolivia:rios_principales_wgs_84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_rios_principales_wgs_84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_rios_principales_wgs_84/datapackage.json`).
