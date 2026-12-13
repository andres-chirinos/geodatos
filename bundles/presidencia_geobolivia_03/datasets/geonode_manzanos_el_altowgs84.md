---
type: "Dataset"
title: "Mapa de Manzanos de El Alto"
description: "El mapa presenta información de la distribución de los manzanos en la ciudad de El Alto. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_manzanos_el_altowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_manzanos_el_altowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanos_el_altowgs84/metadata.json"
    title: "Metadatos de geonode:manzanos_el_altowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanos_el_altowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Manzanos de El Alto"
    alt_label:
      - "geonode:manzanos_el_altowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_manzanos_el_altowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_manzanos_el_altowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6442019
      sha256: "2fb2622d78f607c693daf0d2647f927fa7d2715d194712f15f07a2f7192d6390"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_manzanos_el_altowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17447159
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_manzanos_el_altowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 915217
      sha256: "9bfb656470723cfc937fd7e30b84067ce2c42291dcbe8b401e46e2f09f45657a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanos_el_altowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanos_el_altowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanos_el_altowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.289834, -16.633923, -68.145323, -16.448941]
---

# Mapa de Manzanos de El Alto

El mapa presenta información de la distribución de los manzanos en la ciudad de El Alto.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:manzanos_el_altowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_manzanos_el_altowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_manzanos_el_altowgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13334
- **Extensión WGS84:** `[-68.289834, -16.633923, -68.145323, -16.448941]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanos_el_altowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_manzanos_el_altowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_manzanos_el_altowgs84`).
[^metadata]: Metadatos de geonode:manzanos_el_altowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanos_el_altowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_manzanos_el_altowgs84/datapackage.json`).
