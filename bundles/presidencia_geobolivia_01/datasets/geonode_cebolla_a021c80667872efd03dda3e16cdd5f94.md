---
type: "Dataset"
title: "Producción de Cebolla en el Departamento de La Paz"
description: "Las zonas de producción de este cultivo se ubican en las 5 zonas agroproductivas del Departamento. Existen dos áreas con potencial de producción de este cultivo. Una de las áreas de producción con potencial se ubica al nor-oeste de la zona del Altiplano Norte, municipios circundantes al lago T…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cebolla_a021c80667872efd03dda3e16cdd5f94"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cebolla_a021c80667872efd03dda3e16cdd5f94)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cebolla_a021c80667872efd03dda3e16cdd5f94/metadata.json"
    title: "Metadatos de geonode:cebolla_a021c80667872efd03dda3e16cdd5f94 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cebolla_a021c80667872efd03dda3e16cdd5f94/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Cebolla en el Departamento de La Paz"
    alt_label:
      - "geonode:cebolla_a021c80667872efd03dda3e16cdd5f94"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cebolla_a021c80667872efd03dda3e16cdd5f94"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cebolla_a021c80667872efd03dda3e16cdd5f94/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1509346
      sha256: "365fc97b552e73c73d823fb7b3c1c3b0f3c80d3870d85a44eff51eb0c80435f6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cebolla_a021c80667872efd03dda3e16cdd5f94/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3750471
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cebolla_a021c80667872efd03dda3e16cdd5f94/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 215479
      sha256: "b94bb4801e5f09dbbdc9f476d6b5867315e147ddbed84f0908c44d58e9887070"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cebolla_a021c80667872efd03dda3e16cdd5f94/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cebolla_a021c80667872efd03dda3e16cdd5f94/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cebolla_a021c80667872efd03dda3e16cdd5f94/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -18.046856, -66.732113, -11.849681]
---

# Producción de Cebolla en el Departamento de La Paz

Las zonas de producción de este cultivo se ubican en las 5 zonas agroproductivas del Departamento. Existen dos áreas con potencial de producción de este cultivo. Una de las áreas de producción con potencial se ubica al nor-oeste de la zona del Altiplano Norte, municipios circundantes al lago Titicaca. La otra área de potencial de producción se ubica al centro de la zona del Altiplano Central, que se extiende a municipios colindantes de la zona de los valles Cerrados.

## Ficha técnica

- **Capa original:** `geonode:cebolla_a021c80667872efd03dda3e16cdd5f94`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cebolla_a021c80667872efd03dda3e16cdd5f94`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cebolla_a021c80667872efd03dda3e16cdd5f94)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 83
- **Extensión WGS84:** `[-69.645246, -18.046856, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cebolla_a021c80667872efd03dda3e16cdd5f94/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cebolla_a021c80667872efd03dda3e16cdd5f94) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cebolla_a021c80667872efd03dda3e16cdd5f94`).
[^metadata]: Metadatos de geonode:cebolla_a021c80667872efd03dda3e16cdd5f94 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cebolla_a021c80667872efd03dda3e16cdd5f94/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cebolla_a021c80667872efd03dda3e16cdd5f94/datapackage.json`).
