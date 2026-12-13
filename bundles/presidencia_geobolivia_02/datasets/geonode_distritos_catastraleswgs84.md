---
type: "Dataset"
title: "Mapa de Distritos Catastrales en el Municipio de La Paz"
description: "El mapa presenta información de la clasificación de distritos catastrales en el área urbana del municipio de La Paz. Este documento obedece a un proceso de actualización constante, en base a las modificaciones urbanas que presenta el territorio municipal. Elaborado por Oficialía Mayor de Planificac…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distritos_catastraleswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_distritos_catastraleswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_catastraleswgs84/metadata.json"
    title: "Metadatos de geonode:distritos_catastraleswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_catastraleswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Distritos Catastrales en el Municipio de La Paz"
    alt_label:
      - "geonode:distritos_catastraleswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_distritos_catastraleswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distritos_catastraleswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 106480
      sha256: "9b1753a9a23f9f6837b908c90ac24847ad05050ac46b56f9d1ef6ba4ef7eec22"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distritos_catastraleswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 277063
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distritos_catastraleswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52108
      sha256: "a15d6924e836ff22472707e2ff232cb746f12b298ce7cb56fb40ae55dc804b5a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_catastraleswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_catastraleswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_catastraleswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.243076, -16.609218, -67.648913, -15.810764]
---

# Mapa de Distritos Catastrales en el Municipio de La Paz

El mapa presenta información de la clasificación de distritos catastrales en el área urbana del municipio de La Paz. Este documento obedece a un proceso de actualización constante, en base a las modificaciones urbanas que presenta el territorio municipal.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno.

## Ficha técnica

- **Capa original:** `geonode:distritos_catastraleswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_distritos_catastraleswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distritos_catastraleswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 43
- **Extensión WGS84:** `[-68.243076, -16.609218, -67.648913, -15.810764]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_catastraleswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_distritos_catastraleswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distritos_catastraleswgs84`).
[^metadata]: Metadatos de geonode:distritos_catastraleswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_catastraleswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_catastraleswgs84/datapackage.json`).
