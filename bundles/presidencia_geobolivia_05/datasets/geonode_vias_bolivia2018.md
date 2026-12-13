---
type: "Dataset"
title: "Mapa de Ubicación de Retenes de Peaje y Pesaje en Bolivia_ 2018"
description: "El Mapa muestra las localizaciones de las estaciones de Peaje, Pesos y Dimensiones (Pesaje) que se encuentran actualmente en funcionamiento en Bolivia al mes Marzo 2018. Muestra también el sistema de cobro en cada estación."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia2018/metadata.json"
    title: "Metadatos de geonode:vias_bolivia2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Ubicación de Retenes de Peaje y Pesaje en Bolivia_ 2018"
    alt_label:
      - "geonode:vias_bolivia2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10927
      sha256: "93601d4482964551618728f677d1689268342d24618eb3a49a151d4be69b67c3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41432
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32086
      sha256: "3b3cfebc6d3cce3a2f225dcf3812ea3db62c20809b2e95fdfca8467c52e8db49"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.005334, -22.726211, -57.880514, -11.010624]
---

# Mapa de Ubicación de Retenes de Peaje y Pesaje en Bolivia_ 2018

El Mapa muestra las localizaciones de las estaciones de Peaje, Pesos y Dimensiones (Pesaje) que se encuentran actualmente en funcionamiento en Bolivia al mes Marzo 2018. Muestra también el sistema de cobro en cada estación.

## Ficha técnica

- **Capa original:** `geonode:vias_bolivia2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia2018)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 136
- **Extensión WGS84:** `[-69.005334, -22.726211, -57.880514, -11.010624]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_bolivia2018`).
[^metadata]: Metadatos de geonode:vias_bolivia2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_bolivia2018/datapackage.json`).
