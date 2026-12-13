---
type: "Dataset"
title: "CHUQUISACA_TRIGO"
description: "Capa vectorial bolivia:CHUQUISACA_TRIGO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_trigo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_trigo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_trigo/metadata.json"
    title: "Metadatos de bolivia:CHUQUISACA_TRIGO en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_trigo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CHUQUISACA_TRIGO"
    alt_label:
      - "bolivia:CHUQUISACA_TRIGO"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_trigo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_trigo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14708084
      sha256: "d2e54eacfaf797260bd71c468ffc7eeaed0f7eadb4727eb52df5a51ff709f166"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_trigo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 53185991
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_trigo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4435438
      sha256: "70e3304bbec18e026a3ea0dd1592908f6d68b9a3e6dcae77d3e51e385ed5fd21"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_trigo/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_trigo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_trigo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.679603, -20.921583, -63.984752, -18.349707]
---

# CHUQUISACA_TRIGO

Capa vectorial bolivia:CHUQUISACA_TRIGO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:CHUQUISACA_TRIGO`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_trigo`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_trigo)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 19773
- **Extensión WGS84:** `[-65.679603, -20.921583, -63.984752, -18.349707]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_trigo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_trigo) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_chuquisaca_trigo`).
[^metadata]: Metadatos de bolivia:CHUQUISACA_TRIGO en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_trigo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_chuquisaca_trigo/datapackage.json`).
