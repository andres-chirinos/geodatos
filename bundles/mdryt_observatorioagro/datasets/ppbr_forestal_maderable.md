---
type: "Dataset"
title: "FORESTAL_MADERABLE"
description: "Capa vectorial ppbr:FORESTAL_MADERABLE de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_maderable"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_maderable)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_maderable/metadata.json"
    title: "Metadatos de ppbr:FORESTAL_MADERABLE en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_maderable/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "FORESTAL_MADERABLE"
    alt_label:
      - "ppbr:FORESTAL_MADERABLE"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_maderable"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_maderable/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 39319960
      sha256: "5ec08cb4f529eac51dbc93e84a4bcbffbd8c9813977caafef33c0f2f8d5566ea"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_maderable/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 98727101
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_maderable/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 8269417
      sha256: "e793e02ad7d7f507502f4b59e481a8f6a64da34dc5058cc3ccb778ad5c7088c6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_maderable/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_maderable/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_maderable/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.025081, -22.434363, -57.454855, -13.47638]
---

# FORESTAL_MADERABLE

Capa vectorial ppbr:FORESTAL_MADERABLE de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:FORESTAL_MADERABLE`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_maderable`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_maderable)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 125
- **Extensión WGS84:** `[-69.025081, -22.434363, -57.454855, -13.47638]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_maderable/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_maderable) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_maderable`).
[^metadata]: Metadatos de ppbr:FORESTAL_MADERABLE en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_maderable/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_maderable/datapackage.json`).
