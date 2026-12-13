---
type: "Dataset"
title: "Unidades de conservación del bufeo en Bolivia"
description: "Unidades de Conservación del Bufeo, muestra la distribución histórica de la especie a nivel nacional para el desarrollo de acciones de conservación de la misma."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_16_uc_bufeo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_16_uc_bufeo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_16_uc_bufeo/metadata.json"
    title: "Metadatos de geonode:16_uc_bufeo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_16_uc_bufeo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades de conservación del bufeo en Bolivia"
    alt_label:
      - "geonode:16_uc_bufeo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_16_uc_bufeo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_16_uc_bufeo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11223370
      sha256: "b47c9f845586115f98cc002e82feb87f91c6c6d8d6a69bc6771087326c6cca78"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_16_uc_bufeo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24037631
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_16_uc_bufeo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 672279
      sha256: "760b44b150ef55ef49e49b9cc2c8c2eaa8936c748b3da0744965cae7f3590611"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_16_uc_bufeo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_16_uc_bufeo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_16_uc_bufeo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.658659, -17.345902, -60.370871, -9.660313]
---

# Unidades de conservación del bufeo en Bolivia

Unidades de Conservación del Bufeo, muestra la distribución histórica de la especie a nivel nacional para el desarrollo de acciones de conservación de la misma.

## Ficha técnica

- **Capa original:** `geonode:16_uc_bufeo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_16_uc_bufeo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_16_uc_bufeo)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:3395`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.658659, -17.345902, -60.370871, -9.660313]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_16_uc_bufeo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_16_uc_bufeo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_16_uc_bufeo`).
[^metadata]: Metadatos de geonode:16_uc_bufeo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_16_uc_bufeo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_16_uc_bufeo/datapackage.json`).
