---
type: "Dataset"
title: "Mapa de Centros Primarios del Municipio de La Paz"
description: "El mapa de presenta información de la identificación de centros primarios del municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centros_primarioswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_centros_primarioswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_primarioswgs84/metadata.json"
    title: "Metadatos de geonode:centros_primarioswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_primarioswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Centros Primarios del Municipio de La Paz"
    alt_label:
      - "geonode:centros_primarioswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_centros_primarioswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centros_primarioswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5653
      sha256: "dee661ba8bf2689340b7fb720937b4d13114f0e517c5ba10376851fe594e097b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centros_primarioswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5961
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centros_primarioswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20949
      sha256: "51fc6f7b8cf8a291f0c60a9a3c968af95a3d70003c8e119e5e96e024f024e758"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_primarioswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_primarioswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_primarioswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.133534, -16.549253, -67.668914, -15.673208]
---

# Mapa de Centros Primarios del Municipio de La Paz

El mapa de presenta información de la identificación de centros primarios del municipio de La Paz.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:centros_primarioswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_centros_primarioswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centros_primarioswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-68.133534, -16.549253, -67.668914, -15.673208]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_primarioswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_centros_primarioswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centros_primarioswgs84`).
[^metadata]: Metadatos de geonode:centros_primarioswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_primarioswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_primarioswgs84/datapackage.json`).
