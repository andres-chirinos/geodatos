---
type: "Dataset"
title: "Mapa de jerarquización poblacional de los valles interandinos del departamento de La Paz_ 2000"
description: "Este mapa presenta información de la jerarquización de los asentamientos poblacionales de los valles interandinos del departamento de La Paz, tomando como base el rango poblacional. Producido por el proyecto ZONISIG (Zonificacion Agroecológica y Socioeconomica de los Valles Interandinos de La Paz)…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_jerarquizacionpoblacional2000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_jerarquizacionpoblacional2000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_jerarquizacionpoblacional2000/metadata.json"
    title: "Metadatos de geonode:lp_vi_jerarquizacionpoblacional2000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_jerarquizacionpoblacional2000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de jerarquización poblacional de los valles interandinos del departamento de La Paz_ 2000"
    alt_label:
      - "geonode:lp_vi_jerarquizacionpoblacional2000"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_jerarquizacionpoblacional2000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_jerarquizacionpoblacional2000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 177448
      sha256: "2173034cac12d6c9c709e0996116608417fbe2653e6b881f273fd8cc47d2b4c7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_jerarquizacionpoblacional2000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 528434
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_jerarquizacionpoblacional2000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 117407
      sha256: "5d90fb905cfc268d4a358a7d2447d955eecc6cfab2eef07d7e842c9f82e39ebe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_jerarquizacionpoblacional2000/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_jerarquizacionpoblacional2000/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_jerarquizacionpoblacional2000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.241617, -17.637737, -66.764276, -14.454934]
---

# Mapa de jerarquización poblacional de los valles interandinos del departamento de La Paz_ 2000

Este mapa presenta información de la jerarquización de los asentamientos poblacionales de los valles interandinos del departamento de La Paz, tomando como base el rango poblacional. Producido por el proyecto ZONISIG (Zonificacion Agroecológica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de cooperación en el año 2000, a escala 1:25000.

## Ficha técnica

- **Capa original:** `geonode:lp_vi_jerarquizacionpoblacional2000`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_jerarquizacionpoblacional2000`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_jerarquizacionpoblacional2000)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 180
- **Extensión WGS84:** `[-69.241617, -17.637737, -66.764276, -14.454934]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_jerarquizacionpoblacional2000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_jerarquizacionpoblacional2000) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_jerarquizacionpoblacional2000`).
[^metadata]: Metadatos de geonode:lp_vi_jerarquizacionpoblacional2000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_jerarquizacionpoblacional2000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_jerarquizacionpoblacional2000/datapackage.json`).
