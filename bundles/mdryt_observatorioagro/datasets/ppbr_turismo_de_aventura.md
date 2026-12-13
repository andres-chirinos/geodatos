---
type: "Dataset"
title: "TURISMO_DE_AVENTURA"
description: "Capa vectorial ppbr:TURISMO_DE_AVENTURA de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_turismo_de_aventura"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_turismo_de_aventura)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_turismo_de_aventura/metadata.json"
    title: "Metadatos de ppbr:TURISMO_DE_AVENTURA en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_turismo_de_aventura/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "TURISMO_DE_AVENTURA"
    alt_label:
      - "ppbr:TURISMO_DE_AVENTURA"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_turismo_de_aventura"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_turismo_de_aventura/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 36164
      sha256: "52f1e2c0f0c80a152d15a4621d5fe54822565eb9164d8b7b9540e0d4b2a7db2e"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_turismo_de_aventura/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 96593
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_turismo_de_aventura/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23698
      sha256: "11a7cf31f19f21550ecb3961316b48413a2a10a26ac4d5c67d4be74ef5904270"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_turismo_de_aventura/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_turismo_de_aventura/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_turismo_de_aventura/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.195199, -20.469916, -65.232231, -16.016964]
---

# TURISMO_DE_AVENTURA

Capa vectorial ppbr:TURISMO_DE_AVENTURA de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:TURISMO_DE_AVENTURA`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_turismo_de_aventura`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_turismo_de_aventura)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-69.195199, -20.469916, -65.232231, -16.016964]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_turismo_de_aventura/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_turismo_de_aventura) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_turismo_de_aventura`).
[^metadata]: Metadatos de ppbr:TURISMO_DE_AVENTURA en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_turismo_de_aventura/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_turismo_de_aventura/datapackage.json`).
