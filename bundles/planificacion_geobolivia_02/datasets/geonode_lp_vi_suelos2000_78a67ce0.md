---
type: "Dataset"
title: "Suelos de los valles interandinos del departamento de La Paz"
description: "Información geoespacial de las características edáficas de los valles interandinos de La Paz, delimitadas, definidas y nombradas en seis clases de suelo en su mayoria entisoles, determinadas en relación al paisaje. Los suelos de la región se caracterizan entonces por ser, superficiales y pedregosos…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_suelos2000_78a67ce0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_suelos2000_78a67ce0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_suelos2000_78a67ce0/metadata.json"
    title: "Metadatos de geonode:lp_vi_suelos2000_78a67ce0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_suelos2000_78a67ce0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Suelos de los valles interandinos del departamento de La Paz"
    alt_label:
      - "geonode:lp_vi_suelos2000_78a67ce0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_suelos2000_78a67ce0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_suelos2000_78a67ce0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 292031
      sha256: "a31241146d441df639acb83b11622ba1b779307a04c62cbdd6a0d9622bb55b31"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_suelos2000_78a67ce0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 842300
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_suelos2000_78a67ce0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 163897
      sha256: "8cbe9805ebd35021acd533e53c4faded4f0a2f2ac7d5bc2b9ba0760b12380ea7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_suelos2000_78a67ce0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_suelos2000_78a67ce0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_suelos2000_78a67ce0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.241634, -17.637599, -66.764097, -14.455035]
---

# Suelos de los valles interandinos del departamento de La Paz

Información geoespacial de las características edáficas de los valles interandinos de La Paz, delimitadas, definidas y nombradas en seis clases de suelo en su mayoria entisoles, determinadas en relación al paisaje. Los suelos de la región se caracterizan entonces por ser, superficiales y pedregosos con fuertes limitaciones agrícolas y alto riesgo de erosión. Producido por el proyecto ZONISIG (Zonificacion Agroecológica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de cooperación en el año 2000, a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:lp_vi_suelos2000_78a67ce0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_suelos2000_78a67ce0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_suelos2000_78a67ce0)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 78
- **Extensión WGS84:** `[-69.241634, -17.637599, -66.764097, -14.455035]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_suelos2000_78a67ce0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_suelos2000_78a67ce0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lp_vi_suelos2000_78a67ce0`).
[^metadata]: Metadatos de geonode:lp_vi_suelos2000_78a67ce0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_suelos2000_78a67ce0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lp_vi_suelos2000_78a67ce0/datapackage.json`).
