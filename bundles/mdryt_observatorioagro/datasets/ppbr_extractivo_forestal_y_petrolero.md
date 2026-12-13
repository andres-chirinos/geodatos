---
type: "Dataset"
title: "EXTRACTIVO_FORESTAL_Y_PETROLERO"
description: "Capa vectorial ppbr:EXTRACTIVO_FORESTAL_Y_PETROLERO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_extractivo_forestal_y_petrolero"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_extractivo_forestal_y_petrolero)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_extractivo_forestal_y_petrolero/metadata.json"
    title: "Metadatos de ppbr:EXTRACTIVO_FORESTAL_Y_PETROLERO en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_extractivo_forestal_y_petrolero/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "EXTRACTIVO_FORESTAL_Y_PETROLERO"
    alt_label:
      - "ppbr:EXTRACTIVO_FORESTAL_Y_PETROLERO"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_extractivo_forestal_y_petrolero"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_extractivo_forestal_y_petrolero/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11461119
      sha256: "58101a7cbe7579a3e6212e6e4050989d949d31f8fe2bfa0b645c9bdca2e48204"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_extractivo_forestal_y_petrolero/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28079366
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_extractivo_forestal_y_petrolero/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2287766
      sha256: "397a13c8db32506de6da29868e9686bf424f915a40eb10b2591218c5ebc98a3e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_extractivo_forestal_y_petrolero/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_extractivo_forestal_y_petrolero/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_extractivo_forestal_y_petrolero/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.942912, -22.729197, -62.091537, -17.879657]
---

# EXTRACTIVO_FORESTAL_Y_PETROLERO

Capa vectorial ppbr:EXTRACTIVO_FORESTAL_Y_PETROLERO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:EXTRACTIVO_FORESTAL_Y_PETROLERO`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_extractivo_forestal_y_petrolero`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_extractivo_forestal_y_petrolero)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-64.942912, -22.729197, -62.091537, -17.879657]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_extractivo_forestal_y_petrolero/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_extractivo_forestal_y_petrolero) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_extractivo_forestal_y_petrolero`).
[^metadata]: Metadatos de ppbr:EXTRACTIVO_FORESTAL_Y_PETROLERO en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_extractivo_forestal_y_petrolero/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_extractivo_forestal_y_petrolero/datapackage.json`).
