---
type: "Dataset"
title: "Mapa del Circuito La Paz Magica del Municipio de La Paz"
description: "El mapa resentaa información del circuito La Paz Magica que muestra atractivo turistico del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuito_la_paz_magicawgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_circuito_la_paz_magicawgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_la_paz_magicawgs84/metadata.json"
    title: "Metadatos de geonode:circuito_la_paz_magicawgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_la_paz_magicawgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa del Circuito La Paz Magica del Municipio de La Paz"
    alt_label:
      - "geonode:circuito_la_paz_magicawgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_circuito_la_paz_magicawgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_circuito_la_paz_magicawgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2781
      sha256: "d2519dbfc43154ab0888fe9b7ba44195195946f229c2bd495082281faaa3c8a1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_circuito_la_paz_magicawgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 767
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_circuito_la_paz_magicawgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16837
      sha256: "43014d49639b050e73dc224ac2a6b64a29f92328c71961c3f38dff9ab8e3cf98"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_la_paz_magicawgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_la_paz_magicawgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_la_paz_magicawgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.139303, -16.498521, -68.137032, -16.495697]
---

# Mapa del Circuito La Paz Magica del Municipio de La Paz

El mapa resentaa información del circuito La Paz Magica que muestra atractivo turistico del Municipio de La Paz.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:circuito_la_paz_magicawgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_circuito_la_paz_magicawgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuito_la_paz_magicawgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.139303, -16.498521, -68.137032, -16.495697]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_la_paz_magicawgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_circuito_la_paz_magicawgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuito_la_paz_magicawgs84`).
[^metadata]: Metadatos de geonode:circuito_la_paz_magicawgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_la_paz_magicawgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_la_paz_magicawgs84/datapackage.json`).
