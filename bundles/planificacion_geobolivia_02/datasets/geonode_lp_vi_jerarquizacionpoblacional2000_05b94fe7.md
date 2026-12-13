---
type: "Dataset"
title: "Jerarquización poblacional de los valles interandinos del departamento de La Paz (2000)"
description: "Información geoespacial de la jerarquización de los asentamientos poblacionales de los valles interandinos del departamento de La Paz, tomando como base el rango poblacional. Producido por el proyecto ZONISIG (Zonificacion Agroecológica y Socioeconomica de los Valles Interandinos de La Paz) y conve…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_jerarquizacionpoblacional2000_05b94fe7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_jerarquizacionpoblacional2000_05b94fe7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_jerarquizacionpoblacional2000_05b94fe7/metadata.json"
    title: "Metadatos de geonode:lp_vi_jerarquizacionpoblacional2000_05b94fe7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_jerarquizacionpoblacional2000_05b94fe7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Jerarquización poblacional de los valles interandinos del departamento de La Paz (2000)"
    alt_label:
      - "geonode:lp_vi_jerarquizacionpoblacional2000_05b94fe7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_jerarquizacionpoblacional2000_05b94fe7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_jerarquizacionpoblacional2000_05b94fe7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 176642
      sha256: "7683c91cdc6d8be6811ffa85807ac1e415ed17d1c42dc4a583fb9272c488bd8b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_jerarquizacionpoblacional2000_05b94fe7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 531026
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_jerarquizacionpoblacional2000_05b94fe7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 117407
      sha256: "5d90fb905cfc268d4a358a7d2447d955eecc6cfab2eef07d7e842c9f82e39ebe"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_jerarquizacionpoblacional2000_05b94fe7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_jerarquizacionpoblacional2000_05b94fe7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_jerarquizacionpoblacional2000_05b94fe7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.241617, -17.637737, -66.764276, -14.454934]
---

# Jerarquización poblacional de los valles interandinos del departamento de La Paz (2000)

Información geoespacial de la jerarquización de los asentamientos poblacionales de los valles interandinos del departamento de La Paz, tomando como base el rango poblacional. Producido por el proyecto ZONISIG (Zonificacion Agroecológica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de cooperación en el año 2000, a escala 1:25000.

## Ficha técnica

- **Capa original:** `geonode:lp_vi_jerarquizacionpoblacional2000_05b94fe7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_jerarquizacionpoblacional2000_05b94fe7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_jerarquizacionpoblacional2000_05b94fe7)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 180
- **Extensión WGS84:** `[-69.241617, -17.637737, -66.764276, -14.454934]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_jerarquizacionpoblacional2000_05b94fe7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_jerarquizacionpoblacional2000_05b94fe7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_jerarquizacionpoblacional2000_05b94fe7`).
[^metadata]: Metadatos de geonode:lp_vi_jerarquizacionpoblacional2000_05b94fe7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_jerarquizacionpoblacional2000_05b94fe7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_jerarquizacionpoblacional2000_05b94fe7/datapackage.json`).
