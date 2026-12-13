---
type: "Dataset"
title: "CULTIVOS_AGRICOLAS_MERCADO_LOCAL"
description: "Capa vectorial ppbr:CULTIVOS_AGRICOLAS_MERCADO_LOCAL de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas_mercado_local"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas_mercado_local)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas_mercado_local/metadata.json"
    title: "Metadatos de ppbr:CULTIVOS_AGRICOLAS_MERCADO_LOCAL en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas_mercado_local/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CULTIVOS_AGRICOLAS_MERCADO_LOCAL"
    alt_label:
      - "ppbr:CULTIVOS_AGRICOLAS_MERCADO_LOCAL"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas_mercado_local"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas_mercado_local/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16624903
      sha256: "806df6f030ea2389b09eef12aa1d4f948f127cfd08b3fe47fa41d04dc417fb4b"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas_mercado_local/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 40975863
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas_mercado_local/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2483799
      sha256: "a1af90bbad0dc862b792c83d630cda5ff6f5448f58c04d15f7ad9a58475e133a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas_mercado_local/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas_mercado_local/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas_mercado_local/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.324821, -22.726283, -62.274927, -10.388404]
---

# CULTIVOS_AGRICOLAS_MERCADO_LOCAL

Capa vectorial ppbr:CULTIVOS_AGRICOLAS_MERCADO_LOCAL de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:CULTIVOS_AGRICOLAS_MERCADO_LOCAL`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas_mercado_local`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas_mercado_local)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 184
- **Extensión WGS84:** `[-69.324821, -22.726283, -62.274927, -10.388404]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas_mercado_local/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas_mercado_local) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_cultivos_agricolas_mercado_local`).
[^metadata]: Metadatos de ppbr:CULTIVOS_AGRICOLAS_MERCADO_LOCAL en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas_mercado_local/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_cultivos_agricolas_mercado_local/datapackage.json`).
