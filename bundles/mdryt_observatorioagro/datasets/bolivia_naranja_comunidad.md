---
type: "Dataset"
title: "NARANJA_COMUNIDAD"
description: "Capa vectorial bolivia:NARANJA_COMUNIDAD de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_naranja_comunidad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_naranja_comunidad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_naranja_comunidad/metadata.json"
    title: "Metadatos de bolivia:NARANJA_COMUNIDAD en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_naranja_comunidad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "NARANJA_COMUNIDAD"
    alt_label:
      - "bolivia:NARANJA_COMUNIDAD"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_naranja_comunidad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_naranja_comunidad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 235657
      sha256: "95890c6e748948108cad51c93686378f34ea3ad54e25b79c9f1012779d8badf0"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_naranja_comunidad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1446509
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_naranja_comunidad/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 229092
      sha256: "ba4a096f8aab75a27bc3c0d272ad0c5b5e3976633216cfbbcb437939a288d106"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_naranja_comunidad/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_naranja_comunidad/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_naranja_comunidad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.40728, -22.851619, -58.185763, -10.398056]
---

# NARANJA_COMUNIDAD

Capa vectorial bolivia:NARANJA_COMUNIDAD de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:NARANJA_COMUNIDAD`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_naranja_comunidad`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_naranja_comunidad)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2836
- **Extensión WGS84:** `[-69.40728, -22.851619, -58.185763, -10.398056]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_naranja_comunidad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_naranja_comunidad) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_naranja_comunidad`).
[^metadata]: Metadatos de bolivia:NARANJA_COMUNIDAD en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_naranja_comunidad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_naranja_comunidad/datapackage.json`).
