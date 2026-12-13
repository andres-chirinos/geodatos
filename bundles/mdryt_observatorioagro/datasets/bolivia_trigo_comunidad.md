---
type: "Dataset"
title: "TRIGO_COMUNIDAD"
description: "Capa vectorial bolivia:TRIGO_COMUNIDAD de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_trigo_comunidad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_trigo_comunidad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_trigo_comunidad/metadata.json"
    title: "Metadatos de bolivia:TRIGO_COMUNIDAD en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_trigo_comunidad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "TRIGO_COMUNIDAD"
    alt_label:
      - "bolivia:TRIGO_COMUNIDAD"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_trigo_comunidad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_trigo_comunidad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 547667
      sha256: "3e292df8e2c6b73341bc3b23321a93adaa3b6cf9bdf5bd742229fa597f7c9905"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_trigo_comunidad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3507148
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_trigo_comunidad/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 443425
      sha256: "ad82f53cff3451172020fc39b3a2ff78d36627c7369341dc43bc59b957054def"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_trigo_comunidad/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_trigo_comunidad/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_trigo_comunidad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.314237, -22.61352, -60.985353, -10.329351]
---

# TRIGO_COMUNIDAD

Capa vectorial bolivia:TRIGO_COMUNIDAD de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:TRIGO_COMUNIDAD`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_trigo_comunidad`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_trigo_comunidad)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7038
- **Extensión WGS84:** `[-69.314237, -22.61352, -60.985353, -10.329351]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_trigo_comunidad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_trigo_comunidad) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_trigo_comunidad`).
[^metadata]: Metadatos de bolivia:TRIGO_COMUNIDAD en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_trigo_comunidad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_trigo_comunidad/datapackage.json`).
