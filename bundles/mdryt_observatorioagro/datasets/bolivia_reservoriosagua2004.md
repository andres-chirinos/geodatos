---
type: "Dataset"
title: "ReservoriosAgua2004"
description: "Capa vectorial bolivia:ReservoriosAgua2004 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_reservoriosagua2004"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_reservoriosagua2004)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_reservoriosagua2004/metadata.json"
    title: "Metadatos de bolivia:ReservoriosAgua2004 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_reservoriosagua2004/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ReservoriosAgua2004"
    alt_label:
      - "bolivia:ReservoriosAgua2004"
      - "geodatosbolivia_mdryt_observatorioagro_bolivia_reservoriosagua2004"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_reservoriosagua2004/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 33840
      sha256: "73942b50a8724997061c2b68025aebbd7ab86b2592ff7cd7785e73286bacd05f"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_reservoriosagua2004/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 206119
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_bolivia_reservoriosagua2004/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40457
      sha256: "fadcde7f5a3e62291c9e398e3be06efd1d1d3a4e6e09afb0b85b4d9a359d2826"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_reservoriosagua2004/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_reservoriosagua2004/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_reservoriosagua2004/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.765319, -22.720877, -57.755507, -10.840491]
---

# ReservoriosAgua2004

Capa vectorial bolivia:ReservoriosAgua2004 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `bolivia:ReservoriosAgua2004`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_bolivia_reservoriosagua2004`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_reservoriosagua2004)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 552
- **Extensión WGS84:** `[-68.765319, -22.720877, -57.755507, -10.840491]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_reservoriosagua2004/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_bolivia_reservoriosagua2004) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_bolivia_reservoriosagua2004`).
[^metadata]: Metadatos de bolivia:ReservoriosAgua2004 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_reservoriosagua2004/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/bolivia_reservoriosagua2004/datapackage.json`).
