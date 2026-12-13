---
type: "Dataset"
title: "Mapa de Plazas y Parques en la Ciudad de La Paz_ Bolivia 2019"
description: "El mapa muestra la localización de plazas y parques ubicadas en la ciudad de La Paz, información obtenida del Gobierno Autónomo Municipal de La Paz a julio 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plazas_parques_municipiolpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_plazas_parques_municipiolpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plazas_parques_municipiolpz/metadata.json"
    title: "Metadatos de geonode:plazas_parques_municipiolpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plazas_parques_municipiolpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Plazas y Parques en la Ciudad de La Paz_ Bolivia 2019"
    alt_label:
      - "geonode:plazas_parques_municipiolpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_plazas_parques_municipiolpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plazas_parques_municipiolpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20168
      sha256: "4489756405ac8b6f32678e30cd549831a8741e9b8df07748f98334e686aac1eb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plazas_parques_municipiolpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 85408
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_plazas_parques_municipiolpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25568
      sha256: "7e7505fa028f5438cfb0631e62b6d84092d0ef25e5a1c57af419500c1446fa2a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plazas_parques_municipiolpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plazas_parques_municipiolpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plazas_parques_municipiolpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165811, -16.59012, -67.669822, -15.767983]
---

# Mapa de Plazas y Parques en la Ciudad de La Paz_ Bolivia 2019

El mapa muestra la localización de plazas y parques ubicadas en la ciudad de La Paz, información obtenida del Gobierno Autónomo Municipal de La Paz a julio 2019.

## Ficha técnica

- **Capa original:** `geonode:plazas_parques_municipiolpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_plazas_parques_municipiolpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plazas_parques_municipiolpz)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 270
- **Extensión WGS84:** `[-68.165811, -16.59012, -67.669822, -15.767983]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plazas_parques_municipiolpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_plazas_parques_municipiolpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_plazas_parques_municipiolpz`).
[^metadata]: Metadatos de geonode:plazas_parques_municipiolpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plazas_parques_municipiolpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_plazas_parques_municipiolpz/datapackage.json`).
