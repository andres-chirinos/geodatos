---
type: "Dataset"
title: "Estaciones Meteorológicas del Estado Plurinacional de Bolivia_ 2016"
description: "Este mapa presenta la localización de estaciones meteorológicas en el territorio nacional actualizado por el Servicion Nacional de Metereologia e Hidrologia, estos datos se utilizan tanto para la elaboración de predicciones meteorológicas a partir de modelos numéricos como para estudios climáticos."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estaciones_meteorologicas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estaciones_meteorologicas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_meteorologicas/metadata.json"
    title: "Metadatos de geonode:estaciones_meteorologicas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_meteorologicas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones Meteorológicas del Estado Plurinacional de Bolivia_ 2016"
    alt_label:
      - "geonode:estaciones_meteorologicas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_estaciones_meteorologicas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estaciones_meteorologicas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 25633
      sha256: "297783ce9d58a3f41d4b4491fceb7f6459acb550a5854ed1f65bd0aa085ecf2e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estaciones_meteorologicas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 109651
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estaciones_meteorologicas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40241
      sha256: "e4957f91969147f04be924f68cbacb1ca91fe7dee90e666bfcee5cf5607fbdc7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_meteorologicas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_meteorologicas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_meteorologicas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.4864, -22.7708, -57.8192, -10.8164]
---

# Estaciones Meteorológicas del Estado Plurinacional de Bolivia_ 2016

Este mapa presenta la localización de estaciones meteorológicas en el territorio nacional actualizado por el Servicion Nacional de Metereologia e Hidrologia, estos datos se utilizan tanto para la elaboración de predicciones meteorológicas a partir de modelos numéricos como para estudios climáticos.

## Ficha técnica

- **Capa original:** `geonode:estaciones_meteorologicas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_estaciones_meteorologicas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estaciones_meteorologicas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 319
- **Extensión WGS84:** `[-69.4864, -22.7708, -57.8192, -10.8164]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_meteorologicas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estaciones_meteorologicas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estaciones_meteorologicas`).
[^metadata]: Metadatos de geonode:estaciones_meteorologicas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_meteorologicas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciones_meteorologicas/datapackage.json`).
