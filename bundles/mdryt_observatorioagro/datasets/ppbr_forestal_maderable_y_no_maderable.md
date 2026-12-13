---
type: "Dataset"
title: "FORESTAL_MADERABLE_Y_NO_MADERABLE"
description: "Capa vectorial ppbr:FORESTAL_MADERABLE_Y_NO_MADERABLE de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_maderable_y_no_maderable"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_maderable_y_no_maderable)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_maderable_y_no_maderable/metadata.json"
    title: "Metadatos de ppbr:FORESTAL_MADERABLE_Y_NO_MADERABLE en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_maderable_y_no_maderable/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "FORESTAL_MADERABLE_Y_NO_MADERABLE"
    alt_label:
      - "ppbr:FORESTAL_MADERABLE_Y_NO_MADERABLE"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_maderable_y_no_maderable"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_maderable_y_no_maderable/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 41546534
      sha256: "303eb6a7c9f1ab7ec7636ef73f4bab0e2cf8cf10c54d2a21906f542dad70726e"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_maderable_y_no_maderable/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 102622559
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_maderable_y_no_maderable/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 8645516
      sha256: "7f0ff728b771febaa0c09f838df1e8dbded247e89963f5c207bc7aeb148855f2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_maderable_y_no_maderable/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_maderable_y_no_maderable/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_maderable_y_no_maderable/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.575683, -16.518861, -60.25246, -9.669758]
---

# FORESTAL_MADERABLE_Y_NO_MADERABLE

Capa vectorial ppbr:FORESTAL_MADERABLE_Y_NO_MADERABLE de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:FORESTAL_MADERABLE_Y_NO_MADERABLE`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_maderable_y_no_maderable`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_maderable_y_no_maderable)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-69.575683, -16.518861, -60.25246, -9.669758]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_maderable_y_no_maderable/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_maderable_y_no_maderable) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_forestal_maderable_y_no_maderable`).
[^metadata]: Metadatos de ppbr:FORESTAL_MADERABLE_Y_NO_MADERABLE en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_maderable_y_no_maderable/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_forestal_maderable_y_no_maderable/datapackage.json`).
