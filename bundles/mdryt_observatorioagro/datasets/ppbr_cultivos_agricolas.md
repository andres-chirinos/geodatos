---
type: "Dataset"
title: "CULTIVOS_AGRICOLAS"
description: "Capa vectorial ppbr:CULTIVOS_AGRICOLAS de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas/metadata.json"
    title: "Metadatos de ppbr:CULTIVOS_AGRICOLAS en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CULTIVOS_AGRICOLAS"
    alt_label:
      - "ppbr:CULTIVOS_AGRICOLAS"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32665020
      sha256: "e2fb99d89fc483481dc97481efd6c06a655c7a4c6a4fbf4c260ffe532c44b588"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 81898111
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5023816
      sha256: "9a7c25d56011face1a7bfe1ae51361f37e35cc9db72b2aed6ef227a2e5fe1a81"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.568888, -22.868758, -57.48392, -9.702642]
---

# CULTIVOS_AGRICOLAS

Capa vectorial ppbr:CULTIVOS_AGRICOLAS de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:CULTIVOS_AGRICOLAS`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 299
- **Extensión WGS84:** `[-69.568888, -22.868758, -57.48392, -9.702642]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas`).
[^metadata]: Metadatos de ppbr:CULTIVOS_AGRICOLAS en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas/datapackage.json`).
