---
type: "Dataset"
title: "Reserva de Agua y Conservación de Ecosistemas Montano Río Negro - GAM Coroico"
description: "Información geográfica de la Reserva de Agua y Conservación de Ecosistemas Montano Río Negro, declarada como Área de Reserva Municipal mediante la Ley Municipal Autonómica Nº 137/2020 de fecha 28 de agosto de 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_racem_rio_negro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_racem_rio_negro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_racem_rio_negro/metadata.json"
    title: "Metadatos de geonode:mmaya_racem_rio_negro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_racem_rio_negro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Reserva de Agua y Conservación de Ecosistemas Montano Río Negro - GAM Coroico"
    alt_label:
      - "geonode:mmaya_racem_rio_negro"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_racem_rio_negro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_racem_rio_negro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3256
      sha256: "10b2d05eb8a3c4065e50f78ea65055cb87514c6b7165ad12e31cf84a5e027324"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_racem_rio_negro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1915
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_racem_rio_negro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19558
      sha256: "9eeb6033dcfa46315ee5116558f55c854b196e692e25b859cd4f84a5a24ac873"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_racem_rio_negro/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_racem_rio_negro/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_racem_rio_negro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.815037, -16.32445, -67.714866, -16.218545]
---

# Reserva de Agua y Conservación de Ecosistemas Montano Río Negro - GAM Coroico

Información geográfica de la Reserva de Agua y Conservación de Ecosistemas Montano Río Negro, declarada como Área de Reserva Municipal mediante la Ley Municipal Autonómica Nº 137/2020 de fecha 28 de agosto de 2020.

## Ficha técnica

- **Capa original:** `geonode:mmaya_racem_rio_negro`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_racem_rio_negro`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_racem_rio_negro)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.815037, -16.32445, -67.714866, -16.218545]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_racem_rio_negro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_racem_rio_negro) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_racem_rio_negro`).
[^metadata]: Metadatos de geonode:mmaya_racem_rio_negro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_racem_rio_negro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_racem_rio_negro/datapackage.json`).
