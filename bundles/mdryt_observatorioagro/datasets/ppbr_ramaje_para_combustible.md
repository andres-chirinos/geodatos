---
type: "Dataset"
title: "RAMAJE_PARA_COMBUSTIBLE"
description: "Capa vectorial ppbr:RAMAJE_PARA_COMBUSTIBLE de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_ramaje_para_combustible"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_ramaje_para_combustible)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ramaje_para_combustible/metadata.json"
    title: "Metadatos de ppbr:RAMAJE_PARA_COMBUSTIBLE en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ramaje_para_combustible/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "RAMAJE_PARA_COMBUSTIBLE"
    alt_label:
      - "ppbr:RAMAJE_PARA_COMBUSTIBLE"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_ramaje_para_combustible"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_ramaje_para_combustible/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9456288
      sha256: "8118b8c214e5302f1809def6a55072d52111b40778947d17c7f74f59f388ff01"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_ramaje_para_combustible/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22971582
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_ramaje_para_combustible/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2005081
      sha256: "3126252c99d9557ee4a13c0acd858d7dd8928c18d7abc585ac9161e551873e6e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ramaje_para_combustible/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ramaje_para_combustible/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ramaje_para_combustible/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.544585, -22.571158, -62.656316, -16.842498]
---

# RAMAJE_PARA_COMBUSTIBLE

Capa vectorial ppbr:RAMAJE_PARA_COMBUSTIBLE de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:RAMAJE_PARA_COMBUSTIBLE`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_ramaje_para_combustible`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_ramaje_para_combustible)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 52
- **Extensión WGS84:** `[-68.544585, -22.571158, -62.656316, -16.842498]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ramaje_para_combustible/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_ramaje_para_combustible) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_ramaje_para_combustible`).
[^metadata]: Metadatos de ppbr:RAMAJE_PARA_COMBUSTIBLE en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ramaje_para_combustible/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_ramaje_para_combustible/datapackage.json`).
