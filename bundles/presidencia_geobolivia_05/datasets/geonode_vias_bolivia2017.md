---
type: "Dataset"
title: "Mapa de Ubicación de Retenes de Peaje y Pesaje en Bolivia_ 2017"
description: "Este Mapa muestra las ubicaciones de las estaciones de Peaje y Pesos y Dimensiones (Pesaje) que se encuentran actualmente en funcionamiento en Bolivia al mes Marzo 2017. Muestra también el sistema de cobro en cada estación."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia2017/metadata.json"
    title: "Metadatos de geonode:vias_bolivia2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Ubicación de Retenes de Peaje y Pesaje en Bolivia_ 2017"
    alt_label:
      - "geonode:vias_bolivia2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10915
      sha256: "ef4558aaecaf8bc7f50fcd2bc76cb5dd0ebb62129d600dc622a6d925811a2233"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41351
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31999
      sha256: "8839a1cd7a283682786d6b4de1ce87472d6810c12d46fb102b23a815725a0bc0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.005334, -22.726211, -57.880514, -11.010624]
---

# Mapa de Ubicación de Retenes de Peaje y Pesaje en Bolivia_ 2017

Este Mapa muestra las ubicaciones de las estaciones de Peaje y Pesos y Dimensiones (Pesaje) que se encuentran actualmente en funcionamiento en Bolivia al mes Marzo 2017. Muestra también el sistema de cobro en cada estación.

## Ficha técnica

- **Capa original:** `geonode:vias_bolivia2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 136
- **Extensión WGS84:** `[-69.005334, -22.726211, -57.880514, -11.010624]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia2017`).
[^metadata]: Metadatos de geonode:vias_bolivia2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia2017/datapackage.json`).
