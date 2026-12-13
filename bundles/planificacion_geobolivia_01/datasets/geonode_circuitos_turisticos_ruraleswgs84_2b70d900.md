---
type: "Dataset"
title: "Circuitos Turísticos Rurales en el Municipio de La Paz (2013)"
description: "Información espacial de los circuitos turisticos en el área rural en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_circuitos_turisticos_ruraleswgs84_2b70d900"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_circuitos_turisticos_ruraleswgs84_2b70d900)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuitos_turisticos_ruraleswgs84_2b70d900/metadata.json"
    title: "Metadatos de geonode:circuitos_turisticos_ruraleswgs84_2b70d900 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuitos_turisticos_ruraleswgs84_2b70d900/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Circuitos Turísticos Rurales en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:circuitos_turisticos_ruraleswgs84_2b70d900"
      - "geodatosbolivia_planificacion_geobolivia_geonode_circuitos_turisticos_ruraleswgs84_2b70d900"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_circuitos_turisticos_ruraleswgs84_2b70d900/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 36392
      sha256: "e20b66a273ca57d8d66ebe393c2f60fb1d22f2f78c12d3c2294657eb8c4c6aac"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_circuitos_turisticos_ruraleswgs84_2b70d900/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 92313
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_circuitos_turisticos_ruraleswgs84_2b70d900/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27505
      sha256: "ff4b3dbb76f88c0700e10aa5ddf34ef083feaa79edd2a6604500c70410422b30"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuitos_turisticos_ruraleswgs84_2b70d900/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuitos_turisticos_ruraleswgs84_2b70d900/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuitos_turisticos_ruraleswgs84_2b70d900/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.157211, -16.474114, -67.645057, -15.684658]
---

# Circuitos Turísticos Rurales en el Municipio de La Paz (2013)

Información espacial de los circuitos turisticos en el área rural en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:circuitos_turisticos_ruraleswgs84_2b70d900`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_circuitos_turisticos_ruraleswgs84_2b70d900`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_circuitos_turisticos_ruraleswgs84_2b70d900)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-68.157211, -16.474114, -67.645057, -15.684658]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuitos_turisticos_ruraleswgs84_2b70d900/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_circuitos_turisticos_ruraleswgs84_2b70d900) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_circuitos_turisticos_ruraleswgs84_2b70d900`).
[^metadata]: Metadatos de geonode:circuitos_turisticos_ruraleswgs84_2b70d900 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuitos_turisticos_ruraleswgs84_2b70d900/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuitos_turisticos_ruraleswgs84_2b70d900/datapackage.json`).
