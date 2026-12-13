---
type: "Dataset"
title: "Mapa de estaciones metereologicas de los valles interandinos del departamento de La Paz_ 2000"
description: "Este mapa presenta la distribución espacial del conjunto de estaciones meteorológicas de los valles interandinos del Departamento de La Paz. Producido por el proyecto ZONISIG (Zonificacion Agroecologica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de cooperación en el año 2000…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_estacionesmetereologicas2000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_estacionesmetereologicas2000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_estacionesmetereologicas2000/metadata.json"
    title: "Metadatos de geonode:lp_vi_estacionesmetereologicas2000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_estacionesmetereologicas2000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de estaciones metereologicas de los valles interandinos del departamento de La Paz_ 2000"
    alt_label:
      - "geonode:lp_vi_estacionesmetereologicas2000"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_estacionesmetereologicas2000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_estacionesmetereologicas2000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5983
      sha256: "00d63d95d3f82a337b09e8702066c1d125665c1b8200c08a06d31a63b36c05a2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_estacionesmetereologicas2000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10387
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_estacionesmetereologicas2000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24103
      sha256: "6b36e931abb89453c5fd744d51850f023bb4b104b1673e1f9c844d958908ccc3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_estacionesmetereologicas2000/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_estacionesmetereologicas2000/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_estacionesmetereologicas2000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.275334, -17.600064, -66.955188, -14.810473]
---

# Mapa de estaciones metereologicas de los valles interandinos del departamento de La Paz_ 2000

Este mapa presenta la distribución espacial del conjunto de estaciones meteorológicas de los valles interandinos del Departamento de La Paz. Producido por el proyecto ZONISIG (Zonificacion Agroecologica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de cooperación en el año 2000, a escala 1:25000.

## Ficha técnica

- **Capa original:** `geonode:lp_vi_estacionesmetereologicas2000`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_estacionesmetereologicas2000`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_estacionesmetereologicas2000)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24
- **Extensión WGS84:** `[-69.275334, -17.600064, -66.955188, -14.810473]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_estacionesmetereologicas2000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_estacionesmetereologicas2000) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_estacionesmetereologicas2000`).
[^metadata]: Metadatos de geonode:lp_vi_estacionesmetereologicas2000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_estacionesmetereologicas2000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_estacionesmetereologicas2000/datapackage.json`).
