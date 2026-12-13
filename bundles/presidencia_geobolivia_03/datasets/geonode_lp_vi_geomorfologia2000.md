---
type: "Dataset"
title: "Mapa geomorfológico de los valles interandinos del departamento de La Paz_ 2000"
description: "Este mapa muestra el relieve de la superficie terrestre de los valles interandinos del departamento de La Paz, identificando formas o unidades geomorfológicas que combinan aspectos estructurales y erosivos de la región. Producido por el proyecto ZONISIG (Zonificacion Agroecologica y Socioeconomica…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_geomorfologia2000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_geomorfologia2000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_geomorfologia2000/metadata.json"
    title: "Metadatos de geonode:lp_vi_geomorfologia2000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_geomorfologia2000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa geomorfológico de los valles interandinos del departamento de La Paz_ 2000"
    alt_label:
      - "geonode:lp_vi_geomorfologia2000"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_geomorfologia2000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_geomorfologia2000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 310507
      sha256: "b532c669a4ecdfb733794ee088aa3534944291f2c043e1c2f40653f00d3d19ff"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_geomorfologia2000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 858065
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_geomorfologia2000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 148623
      sha256: "63987212ffc95d0ad91c69fd5b5f290e90cde53b24629f887e7451973af31d72"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_geomorfologia2000/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_geomorfologia2000/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_geomorfologia2000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.241634, -17.637599, -66.764097, -14.455035]
---

# Mapa geomorfológico de los valles interandinos del departamento de La Paz_ 2000

Este mapa muestra el relieve de la superficie terrestre de los valles interandinos del departamento de La Paz, identificando formas o unidades geomorfológicas que combinan aspectos estructurales y erosivos de la región. Producido por el proyecto ZONISIG (Zonificacion Agroecologica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de cooperación en el año 2000, a escala 1:25000.

## Ficha técnica

- **Capa original:** `geonode:lp_vi_geomorfologia2000`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_geomorfologia2000`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_geomorfologia2000)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 68
- **Extensión WGS84:** `[-69.241634, -17.637599, -66.764097, -14.455035]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_geomorfologia2000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_geomorfologia2000) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_geomorfologia2000`).
[^metadata]: Metadatos de geonode:lp_vi_geomorfologia2000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_geomorfologia2000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_geomorfologia2000/datapackage.json`).
