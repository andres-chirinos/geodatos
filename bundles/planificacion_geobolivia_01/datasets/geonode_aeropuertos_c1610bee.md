---
type: "Dataset"
title: "Localización de aeropuertos del Estado Plurinacional Bolivia (2016)"
description: "Información geoespacial de la localización de los principales aeropuertos en el territorio nacional, ocupa una superficie extensa de terreno con pistas adecuadas para el aterrizaje y despegue de aeronaves, información actualizafda que proviene de la Administracion de Aeropuertos y Servicios Auxilia…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aeropuertos_c1610bee"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aeropuertos_c1610bee)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aeropuertos_c1610bee/metadata.json"
    title: "Metadatos de geonode:aeropuertos_c1610bee en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aeropuertos_c1610bee/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de aeropuertos del Estado Plurinacional Bolivia (2016)"
    alt_label:
      - "geonode:aeropuertos_c1610bee"
      - "geodatosbolivia_planificacion_geobolivia_geonode_aeropuertos_c1610bee"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aeropuertos_c1610bee/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6984
      sha256: "53163032a0e20deaa9057989ee3bcbf6037c6a412bcd16591792dd93a21e19ca"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aeropuertos_c1610bee/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16268
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aeropuertos_c1610bee/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21856
      sha256: "f68e33677f214d5a727119620d810fcb7da415178160f64d7ce6a530810d5332"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aeropuertos_c1610bee/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aeropuertos_c1610bee/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aeropuertos_c1610bee/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.095556, -22.770556, -57.823889, -10.888889]
---

# Localización de aeropuertos del Estado Plurinacional Bolivia (2016)

Información geoespacial de la localización de los principales aeropuertos en el territorio nacional, ocupa una superficie extensa de terreno con pistas adecuadas para el aterrizaje y despegue de aeronaves, información actualizafda que proviene de la Administracion de Aeropuertos y Servicios Auxiliares a la Navegacion Aerea (AASANA).

## Ficha técnica

- **Capa original:** `geonode:aeropuertos_c1610bee`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_aeropuertos_c1610bee`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aeropuertos_c1610bee)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 38
- **Extensión WGS84:** `[-69.095556, -22.770556, -57.823889, -10.888889]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aeropuertos_c1610bee/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aeropuertos_c1610bee) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aeropuertos_c1610bee`).
[^metadata]: Metadatos de geonode:aeropuertos_c1610bee en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aeropuertos_c1610bee/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aeropuertos_c1610bee/datapackage.json`).
