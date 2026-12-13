---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Proyectos de Inversión Agua Potable_ Bolivia"
description: "El mapa muestra la georreferenciación y la información relevante de los 139 proyectos de agua potable en la Cuenca Lago Poopó, los tipos son: Agua Potable, Drenaje, Saneamiento, Agua y Saneamiento. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_agua_potable"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_agua_potable)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_agua_potable/metadata.json"
    title: "Metadatos de geonode:cpoopo_agua_potable en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_agua_potable/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Proyectos de Inversión Agua Potable_ Bolivia"
    alt_label:
      - "geonode:cpoopo_agua_potable"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_agua_potable"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_agua_potable/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20033
      sha256: "f830bbdf2c61dfb7591e201981013ea4ff5b6f1d9a2f1701575eb22ff699c240"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_agua_potable/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 83126
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_agua_potable/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36181
      sha256: "cf7d1cca41df08af556e5853f9ef345aafe67ebb640f08da5f5f0c6307afd420"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_agua_potable/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_agua_potable/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_agua_potable/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.057002, -19.690776, -66.440281, -17.2]
---

# Plan Director Cuenca Lago Poopó - Proyectos de Inversión Agua Potable_ Bolivia

El mapa muestra la georreferenciación y la información relevante de los 139 proyectos de agua potable en la Cuenca Lago Poopó, los tipos son: Agua Potable, Drenaje, Saneamiento, Agua y Saneamiento. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018.

## Ficha técnica

- **Capa original:** `geonode:cpoopo_agua_potable`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_agua_potable`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_agua_potable)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 139
- **Extensión WGS84:** `[-68.057002, -19.690776, -66.440281, -17.2]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_agua_potable/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_agua_potable) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cpoopo_agua_potable`).
[^metadata]: Metadatos de geonode:cpoopo_agua_potable en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_agua_potable/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cpoopo_agua_potable/datapackage.json`).
