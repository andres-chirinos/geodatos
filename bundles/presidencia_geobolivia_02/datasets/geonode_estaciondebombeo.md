---
type: "Dataset"
title: "Mapa de las estaciones de bombeo en Bolivia, 2002"
description: "Este mapa muestra la distribución geográfica de las estaciones de Bombeo en Bolivia, estructuras destinadas a elevar un fluido desde un nivel energético inicial a un nivel energético mayor. Su uso es muy extendido en los varios campos de la ingeniería. Elaborado por la Unidad de Ordenamiento Territ…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estaciondebombeo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estaciondebombeo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciondebombeo/metadata.json"
    title: "Metadatos de geonode:estaciondebombeo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciondebombeo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de las estaciones de bombeo en Bolivia, 2002"
    alt_label:
      - "geonode:estaciondebombeo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_estaciondebombeo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estaciondebombeo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2619
      sha256: "dea8211382641194124c565af6384881116bf463ac29e59decd6f56693b61407"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estaciondebombeo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3935
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estaciondebombeo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18384
      sha256: "ded8108b18284818a8cbb6866935d2e86758b68514542041696a3fe5a7391475"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciondebombeo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciondebombeo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciondebombeo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.815953, -22.000522, -63.25579, -17.241653]
---

# Mapa de las estaciones de bombeo en Bolivia, 2002

Este mapa muestra la distribución geográfica de las estaciones de Bombeo en Bolivia, estructuras destinadas a elevar un fluido desde un nivel energético inicial a un nivel energético mayor. Su uso es muy extendido en los varios campos de la ingeniería. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:estaciondebombeo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_estaciondebombeo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estaciondebombeo)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-67.815953, -22.000522, -63.25579, -17.241653]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciondebombeo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estaciondebombeo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estaciondebombeo`).
[^metadata]: Metadatos de geonode:estaciondebombeo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciondebombeo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estaciondebombeo/datapackage.json`).
