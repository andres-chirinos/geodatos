---
type: "Dataset"
title: "Distritos Urbano y Rural del Municipio de La Paz (2013)"
description: "Información espacial de la distribución de los distritos urbanos y rurales en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_distritoswgs84_c8eb3219"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_distritoswgs84_c8eb3219)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distritoswgs84_c8eb3219/metadata.json"
    title: "Metadatos de geonode:distritoswgs84_c8eb3219 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distritoswgs84_c8eb3219/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distritos Urbano y Rural del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:distritoswgs84_c8eb3219"
      - "geodatosbolivia_planificacion_geobolivia_geonode_distritoswgs84_c8eb3219"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_distritoswgs84_c8eb3219/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 64816
      sha256: "e393302fd7f14758793db571d5d6841f51e2fc92455e9731052bd1413dad8890"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_distritoswgs84_c8eb3219/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 292699
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_distritoswgs84_c8eb3219/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52616
      sha256: "9d6dbf765946a93fe04cdc9da6dff88139c55b011827697376e4047ac0dda591"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distritoswgs84_c8eb3219/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distritoswgs84_c8eb3219/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distritoswgs84_c8eb3219/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17166, -16.608977, -67.933016, -16.259127]
---

# Distritos Urbano y Rural del Municipio de La Paz (2013)

Información espacial de la distribución de los distritos urbanos y rurales en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:distritoswgs84_c8eb3219`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_distritoswgs84_c8eb3219`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_distritoswgs84_c8eb3219)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 76
- **Extensión WGS84:** `[-68.17166, -16.608977, -67.933016, -16.259127]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distritoswgs84_c8eb3219/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_distritoswgs84_c8eb3219) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_distritoswgs84_c8eb3219`).
[^metadata]: Metadatos de geonode:distritoswgs84_c8eb3219 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distritoswgs84_c8eb3219/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distritoswgs84_c8eb3219/datapackage.json`).
