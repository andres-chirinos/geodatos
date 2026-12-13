---
type: "Dataset"
title: "NUESTRO_POZO_2023"
description: "Capa vectorial ppbr:NUESTRO_POZO_2023 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_nuestro_pozo_2023"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_nuestro_pozo_2023)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_nuestro_pozo_2023/metadata.json"
    title: "Metadatos de ppbr:NUESTRO_POZO_2023 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_nuestro_pozo_2023/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "NUESTRO_POZO_2023"
    alt_label:
      - "ppbr:NUESTRO_POZO_2023"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_nuestro_pozo_2023"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_nuestro_pozo_2023/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 43252
      sha256: "a1a397562447248814d1424a1f535f31f880da37505c92cce731ae9c7d6df11f"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_nuestro_pozo_2023/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 401064
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_nuestro_pozo_2023/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47766
      sha256: "1f3d8a905eda977920aab1753dd88ac06272f63c9f418c17a15f8cf819417972"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_nuestro_pozo_2023/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_nuestro_pozo_2023/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_nuestro_pozo_2023/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.171228, -21.992085, -61.015748, -14.569979]
---

# NUESTRO_POZO_2023

Capa vectorial ppbr:NUESTRO_POZO_2023 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:NUESTRO_POZO_2023`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_nuestro_pozo_2023`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_nuestro_pozo_2023)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 286
- **Extensión WGS84:** `[-69.171228, -21.992085, -61.015748, -14.569979]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_nuestro_pozo_2023/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_nuestro_pozo_2023) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_nuestro_pozo_2023`).
[^metadata]: Metadatos de ppbr:NUESTRO_POZO_2023 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_nuestro_pozo_2023/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_nuestro_pozo_2023/datapackage.json`).
