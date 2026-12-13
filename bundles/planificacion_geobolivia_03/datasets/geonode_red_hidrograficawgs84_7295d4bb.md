---
type: "Dataset"
title: "Red hidrográfica del Municipio de La Paz (2013)"
description: "El Municipio de La Paz cuenta con una red hidrográfica, donde se identifica los rios principales y afluentes que atraviesan el área urbana del Municipio de La Paz; toda esta red pertenece a la Cuenta Hidrográfica del Amazonas. La Principal arteria fluvial es el Rio Beni, que nace en los nevados del…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_hidrograficawgs84_7295d4bb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_hidrograficawgs84_7295d4bb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrograficawgs84_7295d4bb/metadata.json"
    title: "Metadatos de geonode:red_hidrograficawgs84_7295d4bb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrograficawgs84_7295d4bb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red hidrográfica del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:red_hidrograficawgs84_7295d4bb"
      - "geodatosbolivia_planificacion_geobolivia_geonode_red_hidrograficawgs84_7295d4bb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_hidrograficawgs84_7295d4bb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 277438
      sha256: "87260c5fcf53715f48f4cfc33dac80ce7cc36a0c6e2a2c97ecf941a8f24695d7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_hidrograficawgs84_7295d4bb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 689424
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_hidrograficawgs84_7295d4bb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 125500
      sha256: "218f71e071fc5391f69520ecb651a21355571f98fcaff90208f49d2a0d044351"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrograficawgs84_7295d4bb/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrograficawgs84_7295d4bb/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrograficawgs84_7295d4bb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.168041, -16.648804, -68.015635, -16.431858]
---

# Red hidrográfica del Municipio de La Paz (2013)

El Municipio de La Paz cuenta con una red hidrográfica, donde se identifica los rios principales y afluentes que atraviesan el área urbana del Municipio de La Paz; toda esta red pertenece a la Cuenta Hidrográfica del Amazonas. La Principal arteria fluvial es el Rio Beni, que nace en los nevados del Chacaltaya con el nombre de Choqueyapu; y en la medida que desciende se los conoce con el nombre de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:red_hidrograficawgs84_7295d4bb`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_red_hidrograficawgs84_7295d4bb`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_hidrograficawgs84_7295d4bb)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 480
- **Extensión WGS84:** `[-68.168041, -16.648804, -68.015635, -16.431858]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrograficawgs84_7295d4bb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_hidrograficawgs84_7295d4bb) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_hidrograficawgs84_7295d4bb`).
[^metadata]: Metadatos de geonode:red_hidrograficawgs84_7295d4bb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrograficawgs84_7295d4bb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_hidrograficawgs84_7295d4bb/datapackage.json`).
