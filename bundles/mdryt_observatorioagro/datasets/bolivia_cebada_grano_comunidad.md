---
type: "Dataset"
title: "CEBADA_GRANO_COMUNIDAD"
description: "Capa vectorial bolivia:CEBADA_GRANO_COMUNIDAD de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_cebada_grano_comunidad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_cebada_grano_comunidad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_cebada_grano_comunidad/metadata.json"
    title: "Metadatos de bolivia:CEBADA_GRANO_COMUNIDAD en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_cebada_grano_comunidad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CEBADA_GRANO_COMUNIDAD"
    alt_label:
      - "bolivia:CEBADA_GRANO_COMUNIDAD"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_cebada_grano_comunidad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_cebada_grano_comunidad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 609774
      sha256: "2f262d5a8e649b9b10ea7c2e7b7cbb68d9f7f26cf0b5e4ed7d1ea93484f1c0cd"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_cebada_grano_comunidad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4061140
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_cebada_grano_comunidad/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 481855
      sha256: "8e13e02cde81b64f702b32b84271b52de04fa9c5297e3161420e666722bf7602"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_cebada_grano_comunidad/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_cebada_grano_comunidad/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_cebada_grano_comunidad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.3903, -22.60612, -60.736564, -11.049458]
---

# CEBADA_GRANO_COMUNIDAD

Capa vectorial bolivia:CEBADA_GRANO_COMUNIDAD de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:CEBADA_GRANO_COMUNIDAD`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_cebada_grano_comunidad`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_cebada_grano_comunidad)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7882
- **Extensión WGS84:** `[-69.3903, -22.60612, -60.736564, -11.049458]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_cebada_grano_comunidad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_cebada_grano_comunidad) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_cebada_grano_comunidad`).
[^metadata]: Metadatos de bolivia:CEBADA_GRANO_COMUNIDAD en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_cebada_grano_comunidad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_cebada_grano_comunidad/datapackage.json`).
