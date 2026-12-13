---
type: "Dataset"
title: "CHUQUISACA_MAIZ"
description: "Capa vectorial bolivia:CHUQUISACA_MAIZ de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_maiz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_maiz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_maiz/metadata.json"
    title: "Metadatos de bolivia:CHUQUISACA_MAIZ en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_maiz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CHUQUISACA_MAIZ"
    alt_label:
      - "bolivia:CHUQUISACA_MAIZ"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_maiz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_maiz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42038430
      sha256: "e2d202783cf9386c4898b977ee5dabe60f4ff247e26554b364f3f1202bca707e"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_maiz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 189493113
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_maiz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18442048
      sha256: "6a853a29d69e2d2f226a17ff988eb6bf80dfcedb16cd148f76d744c9d7f4a3c4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_maiz/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_maiz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_maiz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.668015, -21.142569, -62.249297, -18.382405]
---

# CHUQUISACA_MAIZ

Capa vectorial bolivia:CHUQUISACA_MAIZ de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:CHUQUISACA_MAIZ`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_maiz`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_maiz)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 371652
- **Extensión WGS84:** `[-65.668015, -21.142569, -62.249297, -18.382405]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_maiz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_maiz) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_maiz`).
[^metadata]: Metadatos de bolivia:CHUQUISACA_MAIZ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_maiz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_maiz/datapackage.json`).
