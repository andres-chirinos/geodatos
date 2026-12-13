---
type: "Dataset"
title: "Mercados en el Municipio de La Paz (2013)"
description: "Información geoespacial de la identifcación de mercados en el área urbana en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mercadoswgs84_c6385350"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mercadoswgs84_c6385350)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mercadoswgs84_c6385350/metadata.json"
    title: "Metadatos de geonode:mercadoswgs84_c6385350 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mercadoswgs84_c6385350/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mercados en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:mercadoswgs84_c6385350"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mercadoswgs84_c6385350"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mercadoswgs84_c6385350/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8003
      sha256: "8ecb7460ed83a8a11b98443a0fcade652809d3744e9bc77055ddd04ac4c55a5c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mercadoswgs84_c6385350/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27476
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mercadoswgs84_c6385350/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20380
      sha256: "59d5dc0561b9f265575b27cb9f9a93f60844ec6406f256e60d87a7e49fb74a51"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mercadoswgs84_c6385350/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mercadoswgs84_c6385350/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mercadoswgs84_c6385350/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.163019, -16.545169, -68.047128, -16.457036]
---

# Mercados en el Municipio de La Paz (2013)

Información geoespacial de la identifcación de mercados en el área urbana en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:mercadoswgs84_c6385350`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mercadoswgs84_c6385350`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mercadoswgs84_c6385350)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 99
- **Extensión WGS84:** `[-68.163019, -16.545169, -68.047128, -16.457036]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mercadoswgs84_c6385350/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mercadoswgs84_c6385350) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mercadoswgs84_c6385350`).
[^metadata]: Metadatos de geonode:mercadoswgs84_c6385350 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mercadoswgs84_c6385350/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mercadoswgs84_c6385350/datapackage.json`).
