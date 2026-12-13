---
type: "Dataset"
title: "Mapa Farmacias Ciudad de La Paz, Bolivia 2019"
description: "El mapa muestra la localización de las farmacias que se hallan en la ciudad de La Paz, información de la Secretaria Municipal de Desarrollo Económico del Gobierno Autónomo Municipal de La Paz a julio del 2019"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_farmacias_smde_municipiolpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_farmacias_smde_municipiolpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_farmacias_smde_municipiolpz/metadata.json"
    title: "Metadatos de geonode:farmacias_smde_municipiolpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_farmacias_smde_municipiolpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Farmacias Ciudad de La Paz, Bolivia 2019"
    alt_label:
      - "geonode:farmacias_smde_municipiolpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_farmacias_smde_municipiolpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_farmacias_smde_municipiolpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27066
      sha256: "0e30905e6a9d3293832bff24844f337b000409d2000ffab1caf0272ce8afa491"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_farmacias_smde_municipiolpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 191958
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_farmacias_smde_municipiolpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29967
      sha256: "9c1a605e723e2590f9010f30c2d728eb4da0d6e35071c148c11017d811da9f27"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_farmacias_smde_municipiolpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_farmacias_smde_municipiolpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_farmacias_smde_municipiolpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.160658, -16.546156, -68.04324, -16.451058]
---

# Mapa Farmacias Ciudad de La Paz, Bolivia 2019

El mapa muestra la localización de las farmacias que se hallan en la ciudad de La Paz, información de la Secretaria Municipal de Desarrollo Económico del Gobierno Autónomo Municipal de La Paz a julio del 2019

## Ficha técnica

- **Capa original:** `geonode:farmacias_smde_municipiolpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_farmacias_smde_municipiolpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_farmacias_smde_municipiolpz)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 470
- **Extensión WGS84:** `[-68.160658, -16.546156, -68.04324, -16.451058]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_farmacias_smde_municipiolpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_farmacias_smde_municipiolpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_farmacias_smde_municipiolpz`).
[^metadata]: Metadatos de geonode:farmacias_smde_municipiolpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_farmacias_smde_municipiolpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_farmacias_smde_municipiolpz/datapackage.json`).
