---
type: "Dataset"
title: "Mapa de suelos de los valles interandinos del departamento de La Paz"
description: "Este mapa muestra las características edáficas de los valles interandinos de La Paz, delimitadas, definidas y nombradas en seis clases de suelo en su mayoria entisoles, determinadas en relación al paisaje. Los suelos de la región se caracterizan entonces por ser, superficiales y pedregosos con fuer…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_suelos2000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_suelos2000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_suelos2000/metadata.json"
    title: "Metadatos de geonode:lp_vi_suelos2000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_suelos2000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de suelos de los valles interandinos del departamento de La Paz"
    alt_label:
      - "geonode:lp_vi_suelos2000"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_suelos2000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_suelos2000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 308657
      sha256: "f0edfa892ed686c2062e76690478c062dc4c52d3b4defecff5bd36c36262fba9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_suelos2000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 841217
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_suelos2000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 163897
      sha256: "8cbe9805ebd35021acd533e53c4faded4f0a2f2ac7d5bc2b9ba0760b12380ea7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_suelos2000/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_suelos2000/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_suelos2000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.241634, -17.637599, -66.764097, -14.455035]
---

# Mapa de suelos de los valles interandinos del departamento de La Paz

Este mapa muestra las características edáficas de los valles interandinos de La Paz, delimitadas, definidas y nombradas en seis clases de suelo en su mayoria entisoles, determinadas en relación al paisaje. Los suelos de la región se caracterizan entonces por ser, superficiales y pedregosos con fuertes limitaciones agrícolas y alto riesgo de erosión. Producido por el proyecto ZONISIG (Zonificacion Agroecológica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de cooperación en el año 2000, a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:lp_vi_suelos2000`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_suelos2000`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_suelos2000)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 78
- **Extensión WGS84:** `[-69.241634, -17.637599, -66.764097, -14.455035]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_suelos2000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_suelos2000) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_suelos2000`).
[^metadata]: Metadatos de geonode:lp_vi_suelos2000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_suelos2000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_suelos2000/datapackage.json`).
