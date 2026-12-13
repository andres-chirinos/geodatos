---
type: "Dataset"
title: "Circuito San Pedro en el Municipio de La Paz (2013)"
description: "Información espacial del principal circuito en la zona de San Pedro en la ciudad de La Paz, en el municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_circuito_san_pedrowgs84_c8ac9adc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_circuito_san_pedrowgs84_c8ac9adc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_san_pedrowgs84_c8ac9adc/metadata.json"
    title: "Metadatos de geonode:circuito_san_pedrowgs84_c8ac9adc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_san_pedrowgs84_c8ac9adc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Circuito San Pedro en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:circuito_san_pedrowgs84_c8ac9adc"
      - "geodatosbolivia_planificacion_geobolivia_geonode_circuito_san_pedrowgs84_c8ac9adc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_circuito_san_pedrowgs84_c8ac9adc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2828
      sha256: "3ac5c1f179c4b5daeea9ac23ce65d20298f0ba8b2bc53f503a8184d394640332"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_circuito_san_pedrowgs84_c8ac9adc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 773
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_circuito_san_pedrowgs84_c8ac9adc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16824
      sha256: "f2a6d4ee5c2b886be476534698823d051da328952fc276607a7e7edf8f551528"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_san_pedrowgs84_c8ac9adc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_san_pedrowgs84_c8ac9adc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_san_pedrowgs84_c8ac9adc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.138336, -16.503, -68.134705, -16.497429]
---

# Circuito San Pedro en el Municipio de La Paz (2013)

Información espacial del principal circuito en la zona de San Pedro en la ciudad de La Paz, en el municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:circuito_san_pedrowgs84_c8ac9adc`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_circuito_san_pedrowgs84_c8ac9adc`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_circuito_san_pedrowgs84_c8ac9adc)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.138336, -16.503, -68.134705, -16.497429]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_san_pedrowgs84_c8ac9adc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_circuito_san_pedrowgs84_c8ac9adc) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_circuito_san_pedrowgs84_c8ac9adc`).
[^metadata]: Metadatos de geonode:circuito_san_pedrowgs84_c8ac9adc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_san_pedrowgs84_c8ac9adc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_san_pedrowgs84_c8ac9adc/datapackage.json`).
