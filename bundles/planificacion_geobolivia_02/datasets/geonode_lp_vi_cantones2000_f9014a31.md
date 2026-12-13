---
type: "Dataset"
title: "Límites cantonales de los valles interandinos del departamento de La Paz (2000)"
description: "Información geoespacial de la división político administrativa de los cantones de los valles interandinos de La Paz. Producido por el proyecto ZONISIG (Zonificacion Agroecológica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de cooperación en el año 2000, a escala 1:25000."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_cantones2000_f9014a31"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_cantones2000_f9014a31)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_cantones2000_f9014a31/metadata.json"
    title: "Metadatos de geonode:lp_vi_cantones2000_f9014a31 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_cantones2000_f9014a31/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límites cantonales de los valles interandinos del departamento de La Paz (2000)"
    alt_label:
      - "geonode:lp_vi_cantones2000_f9014a31"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_cantones2000_f9014a31"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_cantones2000_f9014a31/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 178071
      sha256: "87b127e5b2b4c3b10a9945b09dd453b500fee8c29088fd8459d852a52ed3ea13"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_cantones2000_f9014a31/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 525407
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_cantones2000_f9014a31/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 115139
      sha256: "2c0faeed54c90b1d4097e36d8135ab640cfa02039655467ba3a810406dab67fa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_cantones2000_f9014a31/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_cantones2000_f9014a31/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_cantones2000_f9014a31/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.241617, -17.637737, -66.764276, -14.454934]
---

# Límites cantonales de los valles interandinos del departamento de La Paz (2000)

Información geoespacial de la división político administrativa de los cantones de los valles interandinos de La Paz. Producido por el proyecto ZONISIG (Zonificacion Agroecológica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de cooperación en el año 2000, a escala 1:25000.

## Ficha técnica

- **Capa original:** `geonode:lp_vi_cantones2000_f9014a31`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_cantones2000_f9014a31`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_cantones2000_f9014a31)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 178
- **Extensión WGS84:** `[-69.241617, -17.637737, -66.764276, -14.454934]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_cantones2000_f9014a31/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_cantones2000_f9014a31) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_cantones2000_f9014a31`).
[^metadata]: Metadatos de geonode:lp_vi_cantones2000_f9014a31 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_cantones2000_f9014a31/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_cantones2000_f9014a31/datapackage.json`).
