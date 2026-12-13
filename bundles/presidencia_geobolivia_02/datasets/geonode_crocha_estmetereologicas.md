---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Estaciones Meteorológicas_ Bolivia"
description: "El mapa muestra las 75 estaciones meteorológicas de la Cuenca del Río Rocha que se halla en el departamento de Cochabamba, datos del Servicio Nacional de Meteorología e Hidrología (SENAMHI), una estación meteorológica es una instalación destinada a medir y registrar regularmente diversas variables…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_estmetereologicas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_estmetereologicas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_estmetereologicas/metadata.json"
    title: "Metadatos de geonode:crocha_estmetereologicas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_estmetereologicas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Estaciones Meteorológicas_ Bolivia"
    alt_label:
      - "geonode:crocha_estmetereologicas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crocha_estmetereologicas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_estmetereologicas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7010
      sha256: "f6e741dd4ab43636c3dfa2d366ea8cba9570b084e9443e313dedf200feeeedd6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_estmetereologicas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29108
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_estmetereologicas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28961
      sha256: "9383a6acfc8e6fe48996b7e4fb936fac22a15287014ca0b56a3b76ff39c3d053"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_estmetereologicas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_estmetereologicas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_estmetereologicas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.47, -17.92, -65.5, -17.22]
---

# Plan Director Cuenca Río Rocha - Estaciones Meteorológicas_ Bolivia

El mapa muestra las 75 estaciones meteorológicas de la Cuenca del Río Rocha que se halla en el departamento de Cochabamba, datos del Servicio Nacional de Meteorología e Hidrología (SENAMHI), una estación meteorológica es una instalación destinada a medir y registrar regularmente diversas variables meteorológicas. Estos datos se utilizan tanto para la elaboración de predicciones meteorológicas a partir de modelos numéricos como para estudios climáticos. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:crocha_estmetereologicas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crocha_estmetereologicas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_estmetereologicas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 75
- **Extensión WGS84:** `[-66.47, -17.92, -65.5, -17.22]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_estmetereologicas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_estmetereologicas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_estmetereologicas`).
[^metadata]: Metadatos de geonode:crocha_estmetereologicas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_estmetereologicas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_estmetereologicas/datapackage.json`).
