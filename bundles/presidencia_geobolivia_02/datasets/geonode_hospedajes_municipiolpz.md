---
type: "Dataset"
title: "Mapa Hospedajes de la Ciudad de La Paz, Bolivia 2019"
description: "El mapa muestra la localización de los hospedajes ubicados en la ciudad de La Paz, información obtenida del Gobierno Autónomo Municipal de La Paz a julio 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hospedajes_municipiolpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hospedajes_municipiolpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospedajes_municipiolpz/metadata.json"
    title: "Metadatos de geonode:hospedajes_municipiolpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospedajes_municipiolpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Hospedajes de la Ciudad de La Paz, Bolivia 2019"
    alt_label:
      - "geonode:hospedajes_municipiolpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_hospedajes_municipiolpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hospedajes_municipiolpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17521
      sha256: "3c71d57e2ec7d68fe8038767eba507c1c14c35cdfe282180486d484125275a54"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hospedajes_municipiolpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 65874
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hospedajes_municipiolpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21725
      sha256: "c609fa1b58447411e73e9d639d1d58c33c811ed9d7f957505fb873e934c27299"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospedajes_municipiolpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospedajes_municipiolpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospedajes_municipiolpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.144828, -16.567702, -68.075659, -16.487964]
---

# Mapa Hospedajes de la Ciudad de La Paz, Bolivia 2019

El mapa muestra la localización de los hospedajes ubicados en la ciudad de La Paz, información obtenida del Gobierno Autónomo Municipal de La Paz a julio 2019.

## Ficha técnica

- **Capa original:** `geonode:hospedajes_municipiolpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_hospedajes_municipiolpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hospedajes_municipiolpz)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 155
- **Extensión WGS84:** `[-68.144828, -16.567702, -68.075659, -16.487964]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospedajes_municipiolpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hospedajes_municipiolpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hospedajes_municipiolpz`).
[^metadata]: Metadatos de geonode:hospedajes_municipiolpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospedajes_municipiolpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospedajes_municipiolpz/datapackage.json`).
