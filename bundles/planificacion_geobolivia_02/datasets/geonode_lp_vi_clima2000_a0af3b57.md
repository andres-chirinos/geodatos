---
type: "Dataset"
title: "Características climáticas de los valles interandinos del departamento de La Paz (2000)"
description: "Información geoespacial que presenta las caracteristicas climáticas de los valles interandinos de La Paz, de acuerdo a la temperatura que se presenta en cada zona. Producido por el proyecto ZONISIG (Zonificacion Agroecológica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de coo…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_clima2000_a0af3b57"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_clima2000_a0af3b57)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_clima2000_a0af3b57/metadata.json"
    title: "Metadatos de geonode:lp_vi_clima2000_a0af3b57 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_clima2000_a0af3b57/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Características climáticas de los valles interandinos del departamento de La Paz (2000)"
    alt_label:
      - "geonode:lp_vi_clima2000_a0af3b57"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_clima2000_a0af3b57"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_clima2000_a0af3b57/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 218188
      sha256: "8d1f5781e9d7997166e22105ebe3f1dfb65eb6c63c3baea7d186b8d8a1402915"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_clima2000_a0af3b57/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 505212
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_clima2000_a0af3b57/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 97751
      sha256: "c3cfe21a5e03fa2b3148c44472c1b614d52f380f5ad37834ac6b0d2098ef71bd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_clima2000_a0af3b57/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_clima2000_a0af3b57/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_clima2000_a0af3b57/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.241655, -17.637734, -66.764238, -14.454931]
---

# Características climáticas de los valles interandinos del departamento de La Paz (2000)

Información geoespacial que presenta las caracteristicas climáticas de los valles interandinos de La Paz, de acuerdo a la temperatura que se presenta en cada zona. Producido por el proyecto ZONISIG (Zonificacion Agroecológica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de cooperación en el año 2000, a escala 1:25000.

## Ficha técnica

- **Capa original:** `geonode:lp_vi_clima2000_a0af3b57`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_clima2000_a0af3b57`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_clima2000_a0af3b57)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 55
- **Extensión WGS84:** `[-69.241655, -17.637734, -66.764238, -14.454931]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_clima2000_a0af3b57/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_clima2000_a0af3b57) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_clima2000_a0af3b57`).
[^metadata]: Metadatos de geonode:lp_vi_clima2000_a0af3b57 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_clima2000_a0af3b57/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_clima2000_a0af3b57/datapackage.json`).
