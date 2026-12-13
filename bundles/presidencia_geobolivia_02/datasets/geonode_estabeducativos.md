---
type: "Dataset"
title: "Locales educativos del Estado Plurinacional de Bolivia_ 2008"
description: "Información geográfica de los Locales Educativos ( escuelas, colegios y centros educativos ) georeferenciados representados por puntos. Esta información fue recopilada y construida en base a planos preimpresos con ayuda de los Directores Distritales de Educación a nivel nacional y el Instituto Naci…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estabeducativos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estabeducativos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estabeducativos/metadata.json"
    title: "Metadatos de geonode:estabeducativos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estabeducativos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Locales educativos del Estado Plurinacional de Bolivia_ 2008"
    alt_label:
      - "geonode:estabeducativos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_estabeducativos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estabeducativos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1261622
      sha256: "6ebb0e084e83090c12ff7a40e8159b671c587bb5c88a287cf6f4ca9998c78080"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estabeducativos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7467766
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estabeducativos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 255288
      sha256: "b2c47c96d672e78517b0feef131afd0fdab0caa95c7ba0e4949ad7be96e0c8e4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estabeducativos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estabeducativos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estabeducativos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.565384, -22.851395, -57.712622, -10.015068]
---

# Locales educativos del Estado Plurinacional de Bolivia_ 2008

Información geográfica de los Locales Educativos ( escuelas, colegios y centros educativos ) georeferenciados representados por puntos. Esta información fue recopilada y construida en base a planos preimpresos con ayuda de los Directores Distritales de Educación a nivel nacional y el Instituto Nacional de Estadística(INE). Para este trabajo no se llegó a la etapa de validación de datos y por tanto ésta información debe ser considerada como referencial. La versión que se presenta corresponde al levantamiento de la gestión 2008 al 95%

## Ficha técnica

- **Capa original:** `geonode:estabeducativos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_estabeducativos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estabeducativos)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14737
- **Extensión WGS84:** `[-69.565384, -22.851395, -57.712622, -10.015068]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estabeducativos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estabeducativos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estabeducativos`).
[^metadata]: Metadatos de geonode:estabeducativos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estabeducativos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estabeducativos/datapackage.json`).
