---
type: "Dataset"
title: "Mapa de Comunidades en el Municipio de La Paz"
description: "El mapa muestra información espacial de la distribución y localización de las comunidades que existen en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_comunidadeswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_comunidadeswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidadeswgs84/metadata.json"
    title: "Metadatos de geonode:comunidadeswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidadeswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Comunidades en el Municipio de La Paz"
    alt_label:
      - "geonode:comunidadeswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_comunidadeswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_comunidadeswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12994
      sha256: "3712a19b3fbd1f883faaed88a899402e5a62f9854dc2726fa8b458ecb5007684"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_comunidadeswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 42420
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_comunidadeswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30798
      sha256: "f95f2097e8e2b2891da62600667bf6f4700e8269653885562c032189449b975a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidadeswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidadeswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidadeswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.147746, -16.549253, -67.64, -15.58268]
---

# Mapa de Comunidades en el Municipio de La Paz

El mapa  muestra información espacial de la distribución y  localización de las comunidades que existen en el Municipio de La Paz.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:comunidadeswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_comunidadeswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_comunidadeswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 92
- **Extensión WGS84:** `[-68.147746, -16.549253, -67.64, -15.58268]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidadeswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_comunidadeswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_comunidadeswgs84`).
[^metadata]: Metadatos de geonode:comunidadeswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidadeswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_comunidadeswgs84/datapackage.json`).
