---
type: "Dataset"
title: "Mapa de zonificación agroecológica y socioeconómica de los valles interandinos del departamento de La Paz_ 2000"
description: "Este mapa presenta la zonificación agrológica y socio-económica de los valles interandinos de La Paz, formulando una propuesta para el Plan de Uso de Suelos, permitiendo conocer las aptitudes, el uso actual de la tierra y las características socio-económicas de la región. Producido por el proyecto…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_zae2000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_zae2000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_zae2000/metadata.json"
    title: "Metadatos de geonode:lp_vi_zae2000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_zae2000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de zonificación agroecológica y socioeconómica de los valles interandinos del departamento de La Paz_ 2000"
    alt_label:
      - "geonode:lp_vi_zae2000"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_zae2000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_zae2000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 343740
      sha256: "e10540d4465c65508e9efd72964162af20f74a5b8e5913b04c3a892a59a4c352"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_zae2000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 947093
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_zae2000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 165163
      sha256: "a7d54b47a67002db6faed61251dc34154862b166825f6bc3f3abfc4113304115"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_zae2000/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_zae2000/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_zae2000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.241634, -17.637599, -66.764097, -14.455035]
---

# Mapa de zonificación agroecológica y socioeconómica de los valles interandinos del departamento de La Paz_ 2000

Este mapa presenta la zonificación agrológica y socio-económica de los valles interandinos de La Paz, formulando una propuesta para el Plan de Uso de Suelos, permitiendo conocer las aptitudes, el uso actual de la tierra y las características socio-económicas de la región. Producido por el proyecto ZONISIG (Zonificacion Agroecológica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de cooperación en el año 2000, a escala 1:25000.

## Ficha técnica

- **Capa original:** `geonode:lp_vi_zae2000`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_zae2000`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_zae2000)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 81
- **Extensión WGS84:** `[-69.241634, -17.637599, -66.764097, -14.455035]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_zae2000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_zae2000) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_zae2000`).
[^metadata]: Metadatos de geonode:lp_vi_zae2000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_zae2000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_zae2000/datapackage.json`).
