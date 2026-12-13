---
type: "Dataset"
title: "Amenaza de sequias en el Departamento de La Paz"
description: "Esta capa es parte del Atlas Productivo del Departamento de La Paz, en el capítulo que considera las Amenazas de Vulnerabilidad al Cámbio Climático."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenaza_sequia_lp"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_amenaza_sequia_lp)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_sequia_lp/metadata.json"
    title: "Metadatos de geonode:amenaza_sequia_lp en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_sequia_lp/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza de sequias en el Departamento de La Paz"
    alt_label:
      - "geonode:amenaza_sequia_lp"
      - "geodatosbolivia_presidencia_geobolivia_geonode_amenaza_sequia_lp"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenaza_sequia_lp/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1548534
      sha256: "c783bea9ebb22a86fe99a9b3aff2d3837b89fab043f4baa57201c3248de19f41"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenaza_sequia_lp/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3916057
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenaza_sequia_lp/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 218024
      sha256: "bb093f2fd1d75b641117ae9d8c73ca2adfcc3f8f3ce00cb036ed2d5db52aeb7e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_sequia_lp/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_sequia_lp/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_sequia_lp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -18.046856, -66.732113, -11.849681]
---

# Amenaza de sequias en el Departamento de La Paz

Esta capa es parte del Atlas Productivo del Departamento de La Paz, en el capítulo que  considera las Amenazas de Vulnerabilidad al Cámbio Climático.

## Ficha técnica

- **Capa original:** `geonode:amenaza_sequia_lp`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_amenaza_sequia_lp`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenaza_sequia_lp)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 87
- **Extensión WGS84:** `[-69.645246, -18.046856, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_sequia_lp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_amenaza_sequia_lp) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenaza_sequia_lp`).
[^metadata]: Metadatos de geonode:amenaza_sequia_lp en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_sequia_lp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenaza_sequia_lp/datapackage.json`).
