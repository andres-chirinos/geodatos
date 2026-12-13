---
type: "Dataset"
title: "Mapa de Bosques 2016_ Bolivia 2017"
description: "Este mapa presenta una clasificación por tipo de Bosque según ecosistema, determinando con mayor precisión los límites entre ecosistemas, identificándose 9 tipos de bosques: Amazónico, Chiquitano, Seco Interandino, Tucumano Boliviano, Chaqueño, Llanuras Inundables, Pantano, Yungas y Andino. Para es…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bosque_2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bosque_2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bosque_2016/metadata.json"
    title: "Metadatos de geonode:bosque_2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bosque_2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Bosques 2016_ Bolivia 2017"
    alt_label:
      - "geonode:bosque_2016"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bosque_2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bosque_2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 257698437
      sha256: "2f2e1a55fcdeb19f7bc5055b654a6631f59b462257fbca652e8b630d392a38d0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bosque_2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 790859912
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bosque_2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44252232
      sha256: "4670b1df1ba3845fa145d442343cdb573253ae03da87e1f3cf49a42171a47fb1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bosque_2016/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bosque_2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bosque_2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.575517, -22.879976, -57.452089, -9.675047]
---

# Mapa de Bosques 2016_ Bolivia 2017

Este mapa presenta una clasificación por tipo de Bosque según ecosistema, determinando con mayor precisión los límites entre ecosistemas, identificándose 9 tipos de bosques: Amazónico, Chiquitano, Seco Interandino, Tucumano Boliviano, Chaqueño, Llanuras Inundables, Pantano, Yungas y Andino. Para esta nueva actualización se utilizaron imágenes satelitales Landsat 8 para la gestión 2016 (al 31 de diciembre), con una resolución espacial de 30 metros. Escala de trabajo 1:80.000. Elaborado en el marco del Proyecto de “ Monitoreo de la Deforestación en la Región Amazónica, 2da Fase” por la Sala de Observación Bolivia - SoB - OTCA, en coordinación con la Dirección General de Gestión y Desarrollo Forestal (DGGDF) del Ministerio de Medio Ambiente y Agua (MMAyA) y Autoridad de Fiscalización y Control de Bosques y Tierra (ABT).

## Ficha técnica

- **Capa original:** `geonode:bosque_2016`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bosque_2016`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bosque_2016)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 197537
- **Extensión WGS84:** `[-69.575517, -22.879976, -57.452089, -9.675047]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bosque_2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bosque_2016) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bosque_2016`).
[^metadata]: Metadatos de geonode:bosque_2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bosque_2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bosque_2016/datapackage.json`).
