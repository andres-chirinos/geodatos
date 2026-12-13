---
type: "Dataset"
title: "Isoyetas de los valles interandinos del departamento de La Paz (2000)"
description: "Información geoespacial que muestra la gradiente de precipitación a partir de la elaboración de isoyetas que representan los promedios de precipitaciones anuales para diferentes lugares de la región. Producido por el proyecto ZONISIG (Zonificacion Agroecológica y Socioeconomica de los Valles Intera…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_isoyetas2000_50bbc8b7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_isoyetas2000_50bbc8b7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_isoyetas2000_50bbc8b7/metadata.json"
    title: "Metadatos de geonode:lp_vi_isoyetas2000_50bbc8b7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_isoyetas2000_50bbc8b7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Isoyetas de los valles interandinos del departamento de La Paz (2000)"
    alt_label:
      - "geonode:lp_vi_isoyetas2000_50bbc8b7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_isoyetas2000_50bbc8b7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_isoyetas2000_50bbc8b7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 78112
      sha256: "e3b4b379241f18aa0c20394262c4fef0b7eaa3c415e64ba1aa725f6d7d435efd"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_isoyetas2000_50bbc8b7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 169935
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_isoyetas2000_50bbc8b7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 62108
      sha256: "c161dd2177b0ccf92158e2c13469d476692648ecce02aaa5b45946a3d7b02190"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_isoyetas2000_50bbc8b7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_isoyetas2000_50bbc8b7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_isoyetas2000_50bbc8b7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.258344, -17.637734, -66.764239, -14.454931]
---

# Isoyetas de los valles interandinos del departamento de La Paz (2000)

Información geoespacial que muestra la gradiente de precipitación a partir de la elaboración de isoyetas que representan los promedios de precipitaciones anuales para diferentes lugares de la región. Producido por el proyecto ZONISIG (Zonificacion Agroecológica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de cooperación en el año 2000, a escala 1:25000.

## Ficha técnica

- **Capa original:** `geonode:lp_vi_isoyetas2000_50bbc8b7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_isoyetas2000_50bbc8b7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_isoyetas2000_50bbc8b7)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-69.258344, -17.637734, -66.764239, -14.454931]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_isoyetas2000_50bbc8b7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_isoyetas2000_50bbc8b7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_isoyetas2000_50bbc8b7`).
[^metadata]: Metadatos de geonode:lp_vi_isoyetas2000_50bbc8b7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_isoyetas2000_50bbc8b7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_isoyetas2000_50bbc8b7/datapackage.json`).
