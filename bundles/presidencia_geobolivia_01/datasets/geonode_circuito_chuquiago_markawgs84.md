---
type: "Dataset"
title: "Mapa del Circuito Chuquiago Marka en el Municipio de La Paz"
description: "El mapa muestra información espacial del principal circuito Chuquiago Marka en la ciudad de La Paz, en el municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuito_chuquiago_markawgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_circuito_chuquiago_markawgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_chuquiago_markawgs84/metadata.json"
    title: "Metadatos de geonode:circuito_chuquiago_markawgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_chuquiago_markawgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa del Circuito Chuquiago Marka en el Municipio de La Paz"
    alt_label:
      - "geonode:circuito_chuquiago_markawgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_circuito_chuquiago_markawgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_circuito_chuquiago_markawgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2949
      sha256: "b15385ba1b63d469cba5a8b9968a009d255350f8086498c64b1d9c7a6848a5ba"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_circuito_chuquiago_markawgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 826
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_circuito_chuquiago_markawgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16850
      sha256: "62066337824085d7a964557022799a5306e5cdcfdc428c403e8e4b64878cf3bc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_chuquiago_markawgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_chuquiago_markawgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_chuquiago_markawgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.139895, -16.495839, -68.133655, -16.491832]
---

# Mapa del Circuito Chuquiago Marka en el Municipio de La Paz

El mapa muestra información espacial del principal circuito Chuquiago Marka en la ciudad de La Paz, en el municipio de La Paz.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:circuito_chuquiago_markawgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_circuito_chuquiago_markawgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuito_chuquiago_markawgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.139895, -16.495839, -68.133655, -16.491832]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_chuquiago_markawgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_circuito_chuquiago_markawgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuito_chuquiago_markawgs84`).
[^metadata]: Metadatos de geonode:circuito_chuquiago_markawgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_chuquiago_markawgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_chuquiago_markawgs84/datapackage.json`).
