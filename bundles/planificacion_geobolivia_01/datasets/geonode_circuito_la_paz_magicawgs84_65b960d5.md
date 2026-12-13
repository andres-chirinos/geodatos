---
type: "Dataset"
title: "Circuito La Paz Mágica del Municipio de La Paz (2013)"
description: "Información geoespacial del circuito La Paz Mágica que muestra atractivo turistico del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_circuito_la_paz_magicawgs84_65b960d5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_circuito_la_paz_magicawgs84_65b960d5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_la_paz_magicawgs84_65b960d5/metadata.json"
    title: "Metadatos de geonode:circuito_la_paz_magicawgs84_65b960d5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_la_paz_magicawgs84_65b960d5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Circuito La Paz Mágica del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:circuito_la_paz_magicawgs84_65b960d5"
      - "geodatosbolivia_planificacion_geobolivia_geonode_circuito_la_paz_magicawgs84_65b960d5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_circuito_la_paz_magicawgs84_65b960d5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2847
      sha256: "7ea79f3a76e05fcf4b5fb7f9fe4d93a56da77f9a19f99c0edcb3faa3e44e9b13"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_circuito_la_paz_magicawgs84_65b960d5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 780
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_circuito_la_paz_magicawgs84_65b960d5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16837
      sha256: "43014d49639b050e73dc224ac2a6b64a29f92328c71961c3f38dff9ab8e3cf98"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_la_paz_magicawgs84_65b960d5/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_la_paz_magicawgs84_65b960d5/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_la_paz_magicawgs84_65b960d5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.139303, -16.498521, -68.137032, -16.495697]
---

# Circuito La Paz Mágica del Municipio de La Paz (2013)

Información geoespacial del circuito La Paz Mágica que muestra atractivo turistico del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:circuito_la_paz_magicawgs84_65b960d5`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_circuito_la_paz_magicawgs84_65b960d5`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_circuito_la_paz_magicawgs84_65b960d5)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.139303, -16.498521, -68.137032, -16.495697]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_la_paz_magicawgs84_65b960d5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_circuito_la_paz_magicawgs84_65b960d5) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_circuito_la_paz_magicawgs84_65b960d5`).
[^metadata]: Metadatos de geonode:circuito_la_paz_magicawgs84_65b960d5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_la_paz_magicawgs84_65b960d5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_circuito_la_paz_magicawgs84_65b960d5/datapackage.json`).
