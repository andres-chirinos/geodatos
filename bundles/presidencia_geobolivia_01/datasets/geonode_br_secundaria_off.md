---
type: "Dataset"
title: "Brecha de sexo (Mujer-Hombre) de la tasa de termino neta de 6º de secundaria del subsistema de educación regular según departamento_ periodo 2012-2022"
description: "Presenta la brecha de género en la tasa de termino a 6to de secundaria, identifica a nivel departamental el tránsito de alumnos del nivel primario hacia el nivel secundario en función del tipo de género y la posibilidad de conclusión del nivel secundario. Elaborado por el Ministerio de Educación y…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_br_secundaria_off"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_br_secundaria_off)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_br_secundaria_off/metadata.json"
    title: "Metadatos de geonode:br_secundaria_off en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_br_secundaria_off/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Brecha de sexo (Mujer-Hombre) de la tasa de termino neta de 6º de secundaria del subsistema de educación regular según departamento_ periodo 2012-2022"
    alt_label:
      - "geonode:br_secundaria_off"
      - "geodatosbolivia_presidencia_geobolivia_geonode_br_secundaria_off"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_br_secundaria_off/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2463321
      sha256: "c8c40e73667bead76fb1c9f3d5a2110871d66b30758e4b7bad59fc78c6fc0050"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_br_secundaria_off/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5069360
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_br_secundaria_off/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 217220
      sha256: "93dee63069bb8115c21e574b5db4b8fde2a460409ba76de88d18230f9b8cdb0a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_br_secundaria_off/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_br_secundaria_off/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_br_secundaria_off/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454433, -9.669631]
---

# Brecha de sexo (Mujer-Hombre) de la tasa de termino neta de 6º de secundaria del subsistema de educación regular según departamento_ periodo 2012-2022

Presenta la brecha de género en la tasa de termino a 6to de secundaria, identifica a nivel departamental el tránsito de alumnos del nivel primario hacia el nivel secundario en función del tipo de género y la posibilidad de conclusión del nivel secundario. Elaborado por el Ministerio de Educación y Culturas) y proyecciones (Instituto Nacional de Estadística).

## Ficha técnica

- **Capa original:** `geonode:br_secundaria_off`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_br_secundaria_off`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_br_secundaria_off)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_br_secundaria_off/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_br_secundaria_off) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_br_secundaria_off`).
[^metadata]: Metadatos de geonode:br_secundaria_off en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_br_secundaria_off/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_br_secundaria_off/datapackage.json`).
