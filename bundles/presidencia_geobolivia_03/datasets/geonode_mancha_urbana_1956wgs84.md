---
type: "Dataset"
title: "Mapa de la Mancha Urbana del Municipio de La Paz_ 1956"
description: "El mapa muestra información de la mancha urbana en el Municipio de La Paz en el año 1956. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_1956wgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_1956wgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_1956wgs84/metadata.json"
    title: "Metadatos de geonode:mancha_urbana_1956wgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_1956wgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de la Mancha Urbana del Municipio de La Paz_ 1956"
    alt_label:
      - "geonode:mancha_urbana_1956wgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_1956wgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_1956wgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28755
      sha256: "8531bfdde9f9df3e1ddf59151ee2532cea60ae3e702d4f581f667925dc32cdfa"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_1956wgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44383
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_1956wgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26018
      sha256: "53592011b5143e42f5e90ba22c7f0c5551b26b284c45b9e9bbb5eefa36adb030"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_1956wgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_1956wgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_1956wgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.164364, -16.549656, -68.077965, -16.476349]
---

# Mapa de la Mancha Urbana del Municipio de La Paz_ 1956

El mapa muestra información de la mancha urbana en el Municipio de La Paz en el año 1956. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:mancha_urbana_1956wgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_1956wgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_1956wgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.164364, -16.549656, -68.077965, -16.476349]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_1956wgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_1956wgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_1956wgs84`).
[^metadata]: Metadatos de geonode:mancha_urbana_1956wgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_1956wgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_1956wgs84/datapackage.json`).
