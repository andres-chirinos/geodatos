---
type: "Dataset"
title: "Mapa de erosion de suelos de los valles interandinos del departamento de La Paz_ 2000"
description: "El mapa presenta el proceso de erosión, caracterizado por el arrastre del suelo por acción del agua o del viento - hídrica o eólica - o como un proceso de desprendimiento y arrastre del suelo. Producido por el proyecto ZONISIG (Zonificación Agroecológica y Socioeconomica de los Valles Interandinos…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_erosion2000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_erosion2000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_erosion2000/metadata.json"
    title: "Metadatos de geonode:lp_vi_erosion2000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_erosion2000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de erosion de suelos de los valles interandinos del departamento de La Paz_ 2000"
    alt_label:
      - "geonode:lp_vi_erosion2000"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_erosion2000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_erosion2000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 159322
      sha256: "0e5b4ea83aca692b9a214c03615a7e583acf641dc4e19c95e344666fbbdbfb2a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_erosion2000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 415362
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_erosion2000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 100322
      sha256: "f46bcf533c684d60268448394171afb50fd3b85330003ba3fab83c79fc62ea73"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_erosion2000/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_erosion2000/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_erosion2000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.241655, -17.637734, -66.764239, -14.454931]
---

# Mapa de erosion de suelos de los valles interandinos del departamento de La Paz_ 2000

El mapa presenta el proceso de erosión, caracterizado por el arrastre del suelo por acción del agua o del viento - hídrica o eólica - o como un proceso de desprendimiento y arrastre del suelo. Producido por el proyecto ZONISIG (Zonificación Agroecológica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de cooperación en el año 2000. Escala 1:25000.

## Ficha técnica

- **Capa original:** `geonode:lp_vi_erosion2000`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_erosion2000`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_erosion2000)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 52
- **Extensión WGS84:** `[-69.241655, -17.637734, -66.764239, -14.454931]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_erosion2000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_erosion2000) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_erosion2000`).
[^metadata]: Metadatos de geonode:lp_vi_erosion2000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_erosion2000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_erosion2000/datapackage.json`).
