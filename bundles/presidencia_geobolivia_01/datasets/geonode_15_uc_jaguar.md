---
type: "Dataset"
title: "Unidades de Conservación del Jaguar en Bolivia"
description: "Unidades de Conservación del Jaguar (por sus siglas en inglés JCU), muestra la distribución histórica de la especie a nivel nacional para el desarrollo de acciones de conservación de la misma."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_15_uc_jaguar"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_15_uc_jaguar)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_15_uc_jaguar/metadata.json"
    title: "Metadatos de geonode:15_uc_jaguar en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_15_uc_jaguar/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades de Conservación del Jaguar en Bolivia"
    alt_label:
      - "geonode:15_uc_jaguar"
      - "geodatosbolivia_presidencia_geobolivia_geonode_15_uc_jaguar"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_15_uc_jaguar/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 447590
      sha256: "b89f23016ca3d45f8363bd990dab854ed6a3a19fcc0b78f7767410e0786f8fe4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_15_uc_jaguar/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 847877
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_15_uc_jaguar/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 56586
      sha256: "427f5dc27994096c71ede26d65e2867d1f95e39db764693ec5e6b18cd6ba9fb3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_15_uc_jaguar/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_15_uc_jaguar/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_15_uc_jaguar/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.067236, -22.88018, -57.454433, -9.669631]
---

# Unidades de Conservación del Jaguar en Bolivia

Unidades de Conservación del Jaguar (por sus siglas en inglés JCU), muestra la distribución histórica de la especie a nivel nacional para el desarrollo de acciones de conservación de la misma.

## Ficha técnica

- **Capa original:** `geonode:15_uc_jaguar`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_15_uc_jaguar`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_15_uc_jaguar)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.067236, -22.88018, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_15_uc_jaguar/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_15_uc_jaguar) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_15_uc_jaguar`).
[^metadata]: Metadatos de geonode:15_uc_jaguar en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_15_uc_jaguar/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_15_uc_jaguar/datapackage.json`).
