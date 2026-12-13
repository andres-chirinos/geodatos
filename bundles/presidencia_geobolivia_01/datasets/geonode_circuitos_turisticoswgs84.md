---
type: "Dataset"
title: "Mapa de Circuito Turistico del Municipio de La Paz"
description: "El mapa presnta información espacial del recorrido de los circuitos turisticos en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticoswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticoswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticoswgs84/metadata.json"
    title: "Metadatos de geonode:circuitos_turisticoswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticoswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Circuito Turistico del Municipio de La Paz"
    alt_label:
      - "geonode:circuitos_turisticoswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticoswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticoswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4693
      sha256: "1413c8f4ea1ea664e30307199a544c53b876ec1169ad107f16939399e6ee9665"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticoswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3200
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticoswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17749
      sha256: "cc9eeb599300900474f8e476f4336e23e0223408a88081363288b939cd75372e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticoswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticoswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticoswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.09823, -16.579123, -68.074445, -16.550448]
---

# Mapa de Circuito Turistico del Municipio de La Paz

El mapa presnta información espacial del recorrido de los circuitos turisticos en el Municipio de La Paz.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:circuitos_turisticoswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticoswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticoswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.09823, -16.579123, -68.074445, -16.550448]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticoswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticoswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuitos_turisticoswgs84`).
[^metadata]: Metadatos de geonode:circuitos_turisticoswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticoswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuitos_turisticoswgs84/datapackage.json`).
