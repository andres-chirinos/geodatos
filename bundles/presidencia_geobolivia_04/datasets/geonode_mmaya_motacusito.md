---
type: "Dataset"
title: "Área Protegida Municipal Motacusito - GAM Puerto Suárez"
description: "Información geográfica del Área Protegida Municipal Motacusito, creada mediante Ley Autonómica Municipal Nº 252/2023 de fecha 10 de julio de 2023."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_motacusito"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_motacusito)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_motacusito/metadata.json"
    title: "Metadatos de geonode:mmaya_motacusito en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_motacusito/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida Municipal Motacusito - GAM Puerto Suárez"
    alt_label:
      - "geonode:mmaya_motacusito"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_motacusito"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_motacusito/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2901
      sha256: "da1f0e81be0d3790e187525293f785e05fa59d6576ed71683931f45f487bc280"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_motacusito/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1121
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_motacusito/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17354
      sha256: "767f34fe58e0bbf8e49b04f0c1b490fb0856bdff3517eea89449f6106b50db88"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_motacusito/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_motacusito/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_motacusito/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-57.890031, -19.036074, -57.856085, -19.005655]
---

# Área Protegida Municipal Motacusito - GAM Puerto Suárez

Información geográfica del Área Protegida Municipal Motacusito, creada mediante Ley Autonómica Municipal Nº 252/2023 de fecha 10 de julio de 2023.

## Ficha técnica

- **Capa original:** `geonode:mmaya_motacusito`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_motacusito`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_motacusito)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32721`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-57.890031, -19.036074, -57.856085, -19.005655]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_motacusito/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_motacusito) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_motacusito`).
[^metadata]: Metadatos de geonode:mmaya_motacusito en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_motacusito/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_motacusito/datapackage.json`).
