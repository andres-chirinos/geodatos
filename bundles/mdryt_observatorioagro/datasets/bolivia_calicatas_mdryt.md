---
type: "Dataset"
title: "calicatas_mdryt"
description: "Capa vectorial bolivia:calicatas_mdryt de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_calicatas_mdryt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_calicatas_mdryt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_calicatas_mdryt/metadata.json"
    title: "Metadatos de bolivia:calicatas_mdryt en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_calicatas_mdryt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "calicatas_mdryt"
    alt_label:
      - "bolivia:calicatas_mdryt"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_calicatas_mdryt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_calicatas_mdryt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 386001
      sha256: "6794378bd1351e264b75d5f571baee42fcee547f831f5b4437f8e5f32ddd83e3"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_calicatas_mdryt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3495948
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_calicatas_mdryt/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 240140
      sha256: "f41b26d27a5d9cdf10f7c5d6b6ad67ea7113562636e88195652c8b7e7d7262f0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_calicatas_mdryt/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_calicatas_mdryt/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_calicatas_mdryt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.596008, -22.881592, -57.765198, -9.798401]
---

# calicatas_mdryt

Capa vectorial bolivia:calicatas_mdryt de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:calicatas_mdryt`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_calicatas_mdryt`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_calicatas_mdryt)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5959
- **Extensión WGS84:** `[-69.596008, -22.881592, -57.765198, -9.798401]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_calicatas_mdryt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_calicatas_mdryt) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_calicatas_mdryt`).
[^metadata]: Metadatos de bolivia:calicatas_mdryt en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_calicatas_mdryt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_calicatas_mdryt/datapackage.json`).
