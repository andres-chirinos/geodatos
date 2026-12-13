---
type: "Dataset"
title: "Mapa de áreas protegidas de los valles interandinos del departamento de La Paz_ 2000"
description: "Este mapa muestra las diferentes áreas protegidas de los valles interandinos de La Paz. Delimitando áreas naturales sin o con poca intervención humana dedicadas a la protección y mantenimiento de la Biodiversidad y de los recursos naturales y culturales asociados, declaradas bajo protección del Est…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_areasprotegidas2000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_areasprotegidas2000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_areasprotegidas2000/metadata.json"
    title: "Metadatos de geonode:lp_vi_areasprotegidas2000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_areasprotegidas2000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de áreas protegidas de los valles interandinos del departamento de La Paz_ 2000"
    alt_label:
      - "geonode:lp_vi_areasprotegidas2000"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_areasprotegidas2000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_areasprotegidas2000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 83811
      sha256: "0ebda3199deadcc12a8e9c685847c8fbdde68626f69330a4679f9552df232dc6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_areasprotegidas2000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 155411
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_areasprotegidas2000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 53485
      sha256: "feecd7ca993dccd700662a9be4b27ba4355b36bd9546ea283b781aa490db305b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_areasprotegidas2000/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_areasprotegidas2000/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_areasprotegidas2000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.241655, -17.637734, -66.764239, -14.454931]
---

# Mapa de áreas protegidas de los valles interandinos del departamento de La Paz_ 2000

Este mapa muestra las diferentes áreas protegidas de los valles interandinos de La Paz. Delimitando áreas naturales sin o con poca intervención humana dedicadas a la protección y mantenimiento de la Biodiversidad y de los recursos naturales y culturales asociados, declaradas bajo protección del Estado por norma. Producido por el proyecto ZONISIG (Zonificacion Agroecológica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de cooperación en el año 2000, a escala 1:25000.

## Ficha técnica

- **Capa original:** `geonode:lp_vi_areasprotegidas2000`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_areasprotegidas2000`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_areasprotegidas2000)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-69.241655, -17.637734, -66.764239, -14.454931]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_areasprotegidas2000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_areasprotegidas2000) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_areasprotegidas2000`).
[^metadata]: Metadatos de geonode:lp_vi_areasprotegidas2000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_areasprotegidas2000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_areasprotegidas2000/datapackage.json`).
