---
type: "Dataset"
title: "PASTOREO_EXTENSIVO"
description: "Capa vectorial ppbr:PASTOREO_EXTENSIVO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_extensivo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_extensivo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_extensivo/metadata.json"
    title: "Metadatos de ppbr:PASTOREO_EXTENSIVO en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_extensivo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PASTOREO_EXTENSIVO"
    alt_label:
      - "ppbr:PASTOREO_EXTENSIVO"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_extensivo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_extensivo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 25032407
      sha256: "a7c20533652c92ee05c0249ea9357547604139f59361e365cde9db29df855b56"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_extensivo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 62395189
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_extensivo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3679601
      sha256: "d15c42297829258766a417444883979d8f90ff05f41a09b95af905dcb89a1b63"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_extensivo/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_extensivo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_extensivo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.631943, -21.98497, -64.108194, -11.472501]
---

# PASTOREO_EXTENSIVO

Capa vectorial ppbr:PASTOREO_EXTENSIVO de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:PASTOREO_EXTENSIVO`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_extensivo`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_extensivo)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 224
- **Extensión WGS84:** `[-69.631943, -21.98497, -64.108194, -11.472501]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_extensivo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_extensivo) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_pastoreo_extensivo`).
[^metadata]: Metadatos de ppbr:PASTOREO_EXTENSIVO en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_extensivo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_pastoreo_extensivo/datapackage.json`).
