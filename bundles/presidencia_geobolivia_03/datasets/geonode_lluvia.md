---
type: "Dataset"
title: "Mapa de precipitacion anual media de la cuenca del altiplano del departamento de La Paz_ 1998"
description: "El mapa muestra las isoyetas de precipitación media que se encuentran en un rango de 350mm a 800mm en el Altiplano de La Paz. El mapa fue realizado a partir de los datos de precipitación de las estaciones meteorológicas. Procesado por el Proyecto de Zonificación Agroecológica y Establecimiento de u…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lluvia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lluvia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lluvia/metadata.json"
    title: "Metadatos de geonode:lluvia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lluvia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de precipitacion anual media de la cuenca del altiplano del departamento de La Paz_ 1998"
    alt_label:
      - "geonode:lluvia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lluvia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lluvia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 33716
      sha256: "5402920cba0cc05d89ad8cf119cd2fcd9d9c438db63c2cd9c0554163920b7c96"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lluvia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 73647
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lluvia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46548
      sha256: "1192cc60072ed1533973038a4831f6ea593211457a32dc0b4b56a3d5bc07ffd0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lluvia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lluvia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lluvia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.64868, -18.058197, -67.463945, -14.659042]
---

# Mapa de precipitacion anual media de la cuenca del altiplano del departamento de La Paz_ 1998

El mapa muestra las isoyetas de precipitación media que se encuentran en un rango de 350mm a 800mm en el Altiplano de La Paz. El mapa fue realizado a partir de los datos de precipitación de las estaciones meteorológicas. Procesado por el Proyecto de Zonificación Agroecológica y Establecimiento de una Base de Datos y Red de Sistema de Información Geográfica en Bolivia - ZONISIG, en el año 1998 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:lluvia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lluvia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lluvia)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-69.64868, -18.058197, -67.463945, -14.659042]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lluvia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lluvia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lluvia`).
[^metadata]: Metadatos de geonode:lluvia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lluvia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lluvia/datapackage.json`).
