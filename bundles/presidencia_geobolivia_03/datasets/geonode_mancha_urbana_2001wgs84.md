---
type: "Dataset"
title: "Mapa de la Mancha Urbana del Municipio de La Paz_ 2001"
description: "El mapa muestra información de la mancha urbana en el Municipio de La Paz en el año 2001. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_2001wgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_2001wgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_2001wgs84/metadata.json"
    title: "Metadatos de geonode:mancha_urbana_2001wgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_2001wgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de la Mancha Urbana del Municipio de La Paz_ 2001"
    alt_label:
      - "geonode:mancha_urbana_2001wgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_2001wgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_2001wgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 363299
      sha256: "86189bde12f63da629edd05619d720f8af5b0232ad34104f0895a659e046e29b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_2001wgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 735040
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_2001wgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 139436
      sha256: "f15430a9837c22aacb4c1b19d7683991b2a5fff8c8796ee504c6c7ae139de933"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_2001wgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_2001wgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_2001wgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170929, -16.601869, -68.018245, -16.437254]
---

# Mapa de la Mancha Urbana del Municipio de La Paz_ 2001

El mapa muestra información de la mancha urbana en el Municipio de La Paz en el año 2001. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:mancha_urbana_2001wgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_2001wgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_2001wgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.170929, -16.601869, -68.018245, -16.437254]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_2001wgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_2001wgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mancha_urbana_2001wgs84`).
[^metadata]: Metadatos de geonode:mancha_urbana_2001wgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_2001wgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mancha_urbana_2001wgs84/datapackage.json`).
