---
type: "Dataset"
title: "Mapa geologico de Bolivia_ 2000"
description: "El conjunto de datos presenta la información geológica y estructural del Estado Plurinacional de Bolivia. Representación a escala de las características geológicas del país, distribución de los distintos tipos de roca y afloramientos en la superficie, su forma y relaciones entre ellos, además de la…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_geologia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_geologia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geologia/metadata.json"
    title: "Metadatos de geonode:geologia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geologia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa geologico de Bolivia_ 2000"
    alt_label:
      - "geonode:geologia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_geologia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_geologia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4500040
      sha256: "63dd13883f16fb8897217027dde383d108b9debdf23dd0525a2e065aa057cff0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_geologia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11986464
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_geologia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1581975
      sha256: "22549dc302aa3fe4132919cd5acc12fce3994f1fdbdfd8491a2f1a210f92e3da"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geologia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geologia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geologia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.668958, -22.909704, -57.458124, -9.68802]
---

# Mapa geologico de Bolivia_ 2000

El conjunto de datos presenta la información geológica y estructural del Estado Plurinacional de Bolivia. Representación a escala de las características geológicas del país, distribución de los distintos tipos de roca y afloramientos en la superficie, su forma y relaciones entre ellos, además de las estructuras geológicas que aparecen, como fallas, pliegues y discordancias, edad geológica, mineralogía y su estructura tectónica. Elaborado por el Servicio Nacional de Geología y Técnico de Minas (SERGEOTECMIN) en el año 2000 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:geologia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_geologia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_geologia)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2658
- **Extensión WGS84:** `[-69.668958, -22.909704, -57.458124, -9.68802]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geologia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_geologia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_geologia`).
[^metadata]: Metadatos de geonode:geologia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geologia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_geologia/datapackage.json`).
