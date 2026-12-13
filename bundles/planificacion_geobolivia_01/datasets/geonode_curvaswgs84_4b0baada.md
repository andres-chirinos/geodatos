---
type: "Dataset"
title: "Curvas de Nivel del Municipio de La Paz (2013)"
description: "Una curva de nivel es aquella línea que en un mapa une todos los puntos que tienen igualdad de condiciones y de altura. La información presenta datos de curvas de nivel que abarca el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_curvaswgs84_4b0baada"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_curvaswgs84_4b0baada)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvaswgs84_4b0baada/metadata.json"
    title: "Metadatos de geonode:curvaswgs84_4b0baada en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvaswgs84_4b0baada/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Curvas de Nivel del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:curvaswgs84_4b0baada"
      - "geodatosbolivia_planificacion_geobolivia_geonode_curvaswgs84_4b0baada"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_curvaswgs84_4b0baada/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22662766
      sha256: "87cada6f3984bcebf594b8aa690cdb78545d4d7c17013bee8525d4f5f1cf3bba"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_curvaswgs84_4b0baada/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 55732685
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_curvaswgs84_4b0baada/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5220799
      sha256: "33374a9beee4ecd2c766f66d40f03cc0e554b1de3b78e4ca3fd435491a16b0b4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvaswgs84_4b0baada/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvaswgs84_4b0baada/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvaswgs84_4b0baada/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.60382, -16.895152, -67.230583, -15.378213]
---

# Curvas de Nivel del Municipio de La Paz (2013)

Una curva de nivel es aquella línea que en un mapa une todos los puntos que tienen igualdad de condiciones y de altura. La información presenta datos de curvas de nivel que abarca el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:curvaswgs84_4b0baada`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_curvaswgs84_4b0baada`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_curvaswgs84_4b0baada)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3720
- **Extensión WGS84:** `[-68.60382, -16.895152, -67.230583, -15.378213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvaswgs84_4b0baada/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_curvaswgs84_4b0baada) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_curvaswgs84_4b0baada`).
[^metadata]: Metadatos de geonode:curvaswgs84_4b0baada en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvaswgs84_4b0baada/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_curvaswgs84_4b0baada/datapackage.json`).
