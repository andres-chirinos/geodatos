---
type: "Dataset"
title: "MANDARINA_COMUNIDAD"
description: "Capa vectorial bolivia:MANDARINA_COMUNIDAD de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_mandarina_comunidad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_mandarina_comunidad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_mandarina_comunidad/metadata.json"
    title: "Metadatos de bolivia:MANDARINA_COMUNIDAD en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_mandarina_comunidad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "MANDARINA_COMUNIDAD"
    alt_label:
      - "bolivia:MANDARINA_COMUNIDAD"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_mandarina_comunidad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_mandarina_comunidad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 235970
      sha256: "cdd0a9e94d2991b22363b5fb05cde0f2977b47a02738e45931625f3d9d4f02b7"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_mandarina_comunidad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1459228
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_mandarina_comunidad/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 228091
      sha256: "047f80c1cbe7b7bed7116e222a6ad68955aced1bd6dca4c932a13b922559d2d5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_mandarina_comunidad/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_mandarina_comunidad/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_mandarina_comunidad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.128764, -22.851619, -58.388562, -10.42897]
---

# MANDARINA_COMUNIDAD

Capa vectorial bolivia:MANDARINA_COMUNIDAD de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:MANDARINA_COMUNIDAD`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_mandarina_comunidad`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_mandarina_comunidad)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2838
- **Extensión WGS84:** `[-69.128764, -22.851619, -58.388562, -10.42897]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_mandarina_comunidad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_mandarina_comunidad) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_mandarina_comunidad`).
[^metadata]: Metadatos de bolivia:MANDARINA_COMUNIDAD en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_mandarina_comunidad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_mandarina_comunidad/datapackage.json`).
