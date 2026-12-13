---
type: "Dataset"
title: "CULTIVOS_DE_HORTALIZAS_Y_FRUTAS"
description: "Capa vectorial ppbr:CULTIVOS_DE_HORTALIZAS_Y_FRUTAS de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_de_hortalizas_y_frutas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_de_hortalizas_y_frutas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_de_hortalizas_y_frutas/metadata.json"
    title: "Metadatos de ppbr:CULTIVOS_DE_HORTALIZAS_Y_FRUTAS en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_de_hortalizas_y_frutas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CULTIVOS_DE_HORTALIZAS_Y_FRUTAS"
    alt_label:
      - "ppbr:CULTIVOS_DE_HORTALIZAS_Y_FRUTAS"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_de_hortalizas_y_frutas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_de_hortalizas_y_frutas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1223421
      sha256: "3bfaf5bf230f9b5b0a9350d4eefbf5e20988c5f733a0558a1bc37a1d6fde12d4"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_de_hortalizas_y_frutas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2565888
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_de_hortalizas_y_frutas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 122327
      sha256: "49f727c097d44fdb14801ca2b0989dce4174425b7c4df022f665b1311a1db1c0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_de_hortalizas_y_frutas/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_de_hortalizas_y_frutas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_de_hortalizas_y_frutas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.935359, -20.840574, -65.19099, -14.12706]
---

# CULTIVOS_DE_HORTALIZAS_Y_FRUTAS

Capa vectorial ppbr:CULTIVOS_DE_HORTALIZAS_Y_FRUTAS de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:CULTIVOS_DE_HORTALIZAS_Y_FRUTAS`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_de_hortalizas_y_frutas`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_de_hortalizas_y_frutas)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-68.935359, -20.840574, -65.19099, -14.12706]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_de_hortalizas_y_frutas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_de_hortalizas_y_frutas) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_de_hortalizas_y_frutas`).
[^metadata]: Metadatos de ppbr:CULTIVOS_DE_HORTALIZAS_Y_FRUTAS en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_de_hortalizas_y_frutas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_de_hortalizas_y_frutas/datapackage.json`).
