---
type: "Dataset"
title: "FRUTOS_AMAZONICOS_2023"
description: "Capa vectorial ppbr:FRUTOS_AMAZONICOS_2023 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_frutos_amazonicos_2023"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_frutos_amazonicos_2023)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_frutos_amazonicos_2023/metadata.json"
    title: "Metadatos de ppbr:FRUTOS_AMAZONICOS_2023 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_frutos_amazonicos_2023/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "FRUTOS_AMAZONICOS_2023"
    alt_label:
      - "ppbr:FRUTOS_AMAZONICOS_2023"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_frutos_amazonicos_2023"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_frutos_amazonicos_2023/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22381
      sha256: "1aa3a95f7075c6e1dfc7fa3b6cad3ba4a19477d125e4f12b60861f6940825fd1"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_frutos_amazonicos_2023/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 87554
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_frutos_amazonicos_2023/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28590
      sha256: "c10e80384ceda8a4ce70a7caf41033a62e7b56302a84dbf546bbfe8cb286be2c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_frutos_amazonicos_2023/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_frutos_amazonicos_2023/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_frutos_amazonicos_2023/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.276128, -15.748766, -65.318772, -10.056582]
---

# FRUTOS_AMAZONICOS_2023

Capa vectorial ppbr:FRUTOS_AMAZONICOS_2023 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:FRUTOS_AMAZONICOS_2023`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_frutos_amazonicos_2023`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_frutos_amazonicos_2023)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 65
- **Extensión WGS84:** `[-69.276128, -15.748766, -65.318772, -10.056582]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_frutos_amazonicos_2023/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_frutos_amazonicos_2023) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_frutos_amazonicos_2023`).
[^metadata]: Metadatos de ppbr:FRUTOS_AMAZONICOS_2023 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_frutos_amazonicos_2023/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_frutos_amazonicos_2023/datapackage.json`).
