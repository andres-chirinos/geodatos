---
type: "Dataset"
title: "Saldo de precipitación menos evapotranspiración de los valles interandinos del departamento de La Paz (2000)"
description: "Información geoespacial del saldo de precipitación menos evapotranspiración de los valles interandinos de La Paz, representando el excedente de agua generado, cuyo almacenamiento es útil en época seca. Producido por el proyecto ZONISIG (Zonificacion Agroecológica y Socioeconomica de los Valles Inte…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_precipitacion_etp2000_65760bbc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_precipitacion_etp2000_65760bbc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_precipitacion_etp2000_65760bbc/metadata.json"
    title: "Metadatos de geonode:lp_vi_precipitacion_etp2000_65760bbc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_precipitacion_etp2000_65760bbc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Saldo de precipitación menos evapotranspiración de los valles interandinos del departamento de La Paz (2000)"
    alt_label:
      - "geonode:lp_vi_precipitacion_etp2000_65760bbc"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_precipitacion_etp2000_65760bbc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_precipitacion_etp2000_65760bbc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 78332
      sha256: "4208c7bcefadf79b8c13688dcf2a5a2b8ea0880e9aaf723cba297b729322597b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_precipitacion_etp2000_65760bbc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 169960
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_precipitacion_etp2000_65760bbc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 61822
      sha256: "ea16b5bf5c85931764fbf3238c7377e16347ee904b3fe26a31ee9f531c6c379e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_precipitacion_etp2000_65760bbc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_precipitacion_etp2000_65760bbc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_precipitacion_etp2000_65760bbc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.241655, -17.637734, -66.764239, -14.454931]
---

# Saldo de precipitación menos evapotranspiración de los valles interandinos del departamento de La Paz (2000)

Información geoespacial del saldo de precipitación menos evapotranspiración de los valles interandinos de La Paz, representando el excedente de agua generado, cuyo almacenamiento es útil en época seca. Producido por el proyecto ZONISIG (Zonificacion Agroecológica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de cooperación en el año 2000, a escala 1:25000.

## Ficha técnica

- **Capa original:** `geonode:lp_vi_precipitacion_etp2000_65760bbc`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_precipitacion_etp2000_65760bbc`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_precipitacion_etp2000_65760bbc)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-69.241655, -17.637734, -66.764239, -14.454931]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_precipitacion_etp2000_65760bbc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_precipitacion_etp2000_65760bbc) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_precipitacion_etp2000_65760bbc`).
[^metadata]: Metadatos de geonode:lp_vi_precipitacion_etp2000_65760bbc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_precipitacion_etp2000_65760bbc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_precipitacion_etp2000_65760bbc/datapackage.json`).
