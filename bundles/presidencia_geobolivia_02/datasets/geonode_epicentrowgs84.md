---
type: "Dataset"
title: "Mapa Epicentros en Territorio Nacional"
description: "El mapa muestra información de la identificación del epicentro es el punto de la superficie terrestre situado en la vertical del foco o hipocentro de un movimiento sísmico y donde este adquiere su máxima intensidad) en territorio nacional. Elaborado por Oficialía Mayor de Planificación para el Desa…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_epicentrowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_epicentrowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_epicentrowgs84/metadata.json"
    title: "Metadatos de geonode:epicentrowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_epicentrowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Epicentros en Territorio Nacional"
    alt_label:
      - "geonode:epicentrowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_epicentrowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_epicentrowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7580
      sha256: "5013f3ba606fd0c10e3b6dff51784a58662ae9687d272f3ab066ebf0e926c5c0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_epicentrowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17699
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_epicentrowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25100
      sha256: "4a531236d1ba0dd90c13ec9fcfb38cde9d429fd4864517e79e26636cfb79ae49"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_epicentrowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_epicentrowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_epicentrowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.67, -22.95, -63.0, -13.89]
---

# Mapa Epicentros en Territorio Nacional

El mapa muestra información de la identificación del epicentro  es el punto de la superficie terrestre situado en la vertical del foco o hipocentro de un movimiento sísmico y donde este adquiere su máxima intensidad) en territorio nacional.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:epicentrowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_epicentrowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_epicentrowgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 46
- **Extensión WGS84:** `[-68.67, -22.95, -63.0, -13.89]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_epicentrowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_epicentrowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_epicentrowgs84`).
[^metadata]: Metadatos de geonode:epicentrowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_epicentrowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_epicentrowgs84/datapackage.json`).
