---
type: "Dataset"
title: "Circuito de los Miradores en el Municipio de La Paz (2013)"
description: "Información geoespacial del recorrido del circuito de los miradores en el área urbana en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_circuito_miradoreswgs84_35842fe3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_circuito_miradoreswgs84_35842fe3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_miradoreswgs84_35842fe3/metadata.json"
    title: "Metadatos de geonode:circuito_miradoreswgs84_35842fe3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_miradoreswgs84_35842fe3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Circuito de los Miradores en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:circuito_miradoreswgs84_35842fe3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_circuito_miradoreswgs84_35842fe3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_circuito_miradoreswgs84_35842fe3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5514
      sha256: "f9bcd7f4003eaac0e9655139bfc16e0616b5f14fc3ea879374328dd605b89c34"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_circuito_miradoreswgs84_35842fe3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6385
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_circuito_miradoreswgs84_35842fe3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19191
      sha256: "a73b79d4f8a7c8e86645893d71a8dbaa0f4bc891a0de766534d4d8c546e8b0ce"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_miradoreswgs84_35842fe3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_miradoreswgs84_35842fe3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_miradoreswgs84_35842fe3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170907, -16.517622, -68.103892, -16.482056]
---

# Circuito de los Miradores en el Municipio de La Paz (2013)

Información geoespacial del recorrido del circuito de los miradores en el área urbana en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:circuito_miradoreswgs84_35842fe3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_circuito_miradoreswgs84_35842fe3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_circuito_miradoreswgs84_35842fe3)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.170907, -16.517622, -68.103892, -16.482056]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_miradoreswgs84_35842fe3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_circuito_miradoreswgs84_35842fe3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_circuito_miradoreswgs84_35842fe3`).
[^metadata]: Metadatos de geonode:circuito_miradoreswgs84_35842fe3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_miradoreswgs84_35842fe3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_miradoreswgs84_35842fe3/datapackage.json`).
