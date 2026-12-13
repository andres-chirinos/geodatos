---
type: "Dataset"
title: "Mapa de Bosques de Bolivia_ 2015"
description: "Este mapa presenta una clasificación por tipo de Bosque según ecosistema, determinando con mayor precisión los límites entre ecosistemas, identificándose 9 tipos de bosques: bosque amazónico, bosque chiquitano, bosque seco interandino, bosque boliviano tucumano, bosque chaqueño, bosque de llanuras…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bosque2015"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bosque2015)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bosque2015/metadata.json"
    title: "Metadatos de geonode:bosque2015 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bosque2015/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Bosques de Bolivia_ 2015"
    alt_label:
      - "geonode:bosque2015"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bosque2015"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bosque2015/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 253682328
      sha256: "200642dcb4dca96b8c4b3cadf9b5714d2525d79600fe9829bb963cb7bcbf0420"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bosque2015/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 790532296
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bosque2015/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 49338721
      sha256: "e59c34eb58b6b38b458ef31c7838359362743b4c3f4e015f29f3531e137aced0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bosque2015/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bosque2015/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bosque2015/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.57552, -22.880483, -57.454848, -9.675047]
---

# Mapa de Bosques de Bolivia_ 2015

Este mapa presenta una clasificación por tipo de Bosque según ecosistema, determinando con mayor precisión los límites entre ecosistemas, identificándose 9 tipos de bosques: bosque amazónico, bosque chiquitano, bosque seco interandino, bosque boliviano tucumano, bosque chaqueño, bosque de llanuras inundables, bosque de pantanal, bosque de yungas y bosque andino. Elaborado en el marco del proyecto de “Monitoreo de la Deforestación en la Región Amazónica” por la Sala de Observación Bolivia / OTCA (SoB / OTCA), en coordinación con la Dirección General de Gestión y Desarrollo Forestal (DGGDF) del Ministerio de Medio Ambiente y Agua (MMAyA) con datos para el año 2015.

## Ficha técnica

- **Capa original:** `geonode:bosque2015`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bosque2015`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bosque2015)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 216972
- **Extensión WGS84:** `[-69.57552, -22.880483, -57.454848, -9.675047]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bosque2015/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bosque2015) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bosque2015`).
[^metadata]: Metadatos de geonode:bosque2015 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bosque2015/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bosque2015/datapackage.json`).
