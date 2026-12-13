---
type: "Dataset"
title: "LPZ_quema2023"
description: "Capa vectorial ppbr:LPZ_quema2023 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_lpz_quema2023"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_lpz_quema2023)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_lpz_quema2023/metadata.json"
    title: "Metadatos de ppbr:LPZ_quema2023 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_lpz_quema2023/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LPZ_quema2023"
    alt_label:
      - "ppbr:LPZ_quema2023"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_lpz_quema2023"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_lpz_quema2023/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9879452
      sha256: "6633ff8f4f651be9496d3ce8df33850e643ebab833140a33b980ad2ef46299d1"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_lpz_quema2023/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 38060350
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_lpz_quema2023/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1003081
      sha256: "5956aeaf311c42c84fbdd39821dcce9a9e2106eec7e0520c7be15a2b9b5d2561"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_lpz_quema2023/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_lpz_quema2023/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_lpz_quema2023/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468943, -17.418932, -66.74182, -12.203604]
---

# LPZ_quema2023

Capa vectorial ppbr:LPZ_quema2023 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:LPZ_quema2023`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_lpz_quema2023`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_lpz_quema2023)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4942
- **Extensión WGS84:** `[-69.468943, -17.418932, -66.74182, -12.203604]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_lpz_quema2023/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_lpz_quema2023) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_lpz_quema2023`).
[^metadata]: Metadatos de ppbr:LPZ_quema2023 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_lpz_quema2023/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_lpz_quema2023/datapackage.json`).
