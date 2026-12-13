---
type: "Dataset"
title: "FRUTOS_DEL_VALLE_2023"
description: "Capa vectorial ppbr:FRUTOS_DEL_VALLE_2023 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_frutos_del_valle_2023"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_frutos_del_valle_2023)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_frutos_del_valle_2023/metadata.json"
    title: "Metadatos de ppbr:FRUTOS_DEL_VALLE_2023 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_frutos_del_valle_2023/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "FRUTOS_DEL_VALLE_2023"
    alt_label:
      - "ppbr:FRUTOS_DEL_VALLE_2023"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_frutos_del_valle_2023"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_frutos_del_valle_2023/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 26373
      sha256: "ba741c483093fd7c5891fa7e97317d751eb22b2214e0ead416651cf95b9fcc97"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_frutos_del_valle_2023/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 120693
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_frutos_del_valle_2023/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35911
      sha256: "541a2096d595912db3b9aa1cdd76664d162cf067f2c28cf621bb197fe29f8535"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_frutos_del_valle_2023/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_frutos_del_valle_2023/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_frutos_del_valle_2023/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.704718, -22.091677, -60.699457, -15.507878]
---

# FRUTOS_DEL_VALLE_2023

Capa vectorial ppbr:FRUTOS_DEL_VALLE_2023 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:FRUTOS_DEL_VALLE_2023`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_frutos_del_valle_2023`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_frutos_del_valle_2023)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 92
- **Extensión WGS84:** `[-68.704718, -22.091677, -60.699457, -15.507878]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_frutos_del_valle_2023/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_frutos_del_valle_2023) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_frutos_del_valle_2023`).
[^metadata]: Metadatos de ppbr:FRUTOS_DEL_VALLE_2023 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_frutos_del_valle_2023/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_frutos_del_valle_2023/datapackage.json`).
