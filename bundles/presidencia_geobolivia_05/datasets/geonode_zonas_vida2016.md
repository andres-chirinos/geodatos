---
type: "Dataset"
title: "Mapa de Zonas de Vida de Bolivia_ 2016"
description: "Este mapa muestra la cobertura de Zonas de Vida del territorio boliviano, que es el resultado de la combinación de variables fisiográficas, suelos, climáticas, hidrológicas, bioclimas, biodiversidad y bosques. El análisis empleado para este mapa es la técnica de \"Análisis de conglomerados\". Elabora…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zonas_vida2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_zonas_vida2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_vida2016/metadata.json"
    title: "Metadatos de geonode:zonas_vida2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_vida2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Zonas de Vida de Bolivia_ 2016"
    alt_label:
      - "geonode:zonas_vida2016"
      - "geodatosbolivia_presidencia_geobolivia_geonode_zonas_vida2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zonas_vida2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17427344
      sha256: "9778e0bd93b4227d9d50a2e16315244cf3766c4aee56f996c419b256557bc020"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zonas_vida2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 51684506
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zonas_vida2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6928916
      sha256: "07364ef78f49fc846f7fd5e85f0671e401e1c6a4282431c68dc080470408346d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_vida2016/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_vida2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_vida2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.638718, -22.904037, -57.454434, -9.671672]
---

# Mapa de Zonas de Vida de Bolivia_ 2016

Este mapa muestra la cobertura de Zonas de Vida del territorio boliviano, que es el resultado de la combinación de variables fisiográficas, suelos, climáticas, hidrológicas, bioclimas, biodiversidad y bosques. El análisis empleado para este mapa es la técnica de "Análisis de conglomerados". Elaborado por el Viceministerio de Planificación y Coordinación, en el año 2016 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:zonas_vida2016`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_zonas_vida2016`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zonas_vida2016)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2496
- **Extensión WGS84:** `[-69.638718, -22.904037, -57.454434, -9.671672]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_vida2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_zonas_vida2016) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zonas_vida2016`).
[^metadata]: Metadatos de geonode:zonas_vida2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_vida2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_vida2016/datapackage.json`).
