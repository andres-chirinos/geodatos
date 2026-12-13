---
type: "Dataset"
title: "Mapa Hidrogeologico de la cuenca del altiplano del departamento de La Paz, 1998"
description: "Este mapa temático muestra las diferentes formaciones geológicas, para la gestión estratégica de los recursos hídricos, representan la morfología de las napas freáticas, los flujos, reservorios, acuíferos, localización y sus niveles de base, obtenidas a partir de las curvas hidrohipsas, determinada…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hidrogeo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hidrogeo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrogeo/metadata.json"
    title: "Metadatos de geonode:hidrogeo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrogeo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Hidrogeologico de la cuenca del altiplano del departamento de La Paz, 1998"
    alt_label:
      - "geonode:hidrogeo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_hidrogeo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hidrogeo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 131283
      sha256: "697708dc145226de0f3cf7e29a042deecfee7e8da1e242250efbd71481a668ff"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hidrogeo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 399922
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hidrogeo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 125082
      sha256: "6d8144727eab03803c59bec9f10ec147bb3bff893d253a5536858a3b0e4c3ba1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrogeo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrogeo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrogeo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643888, -18.059976, -67.461383, -14.655634]
---

# Mapa Hidrogeologico de la cuenca del altiplano del departamento de La Paz, 1998

Este mapa temático muestra las diferentes formaciones geológicas, para la gestión estratégica de los recursos hídricos, representan la morfología de las napas freáticas, los flujos, reservorios, acuíferos, localización  y sus niveles de base, obtenidas a partir de las curvas hidrohipsas,  determinadas condiciones que cambian con el paso del tiempo. Procesado por el  Proyecto de Zonificación Agroecológica y Establecimiento de una Base de Datos y Red de Sistema de Información Geográfica en Bolivia - ZONISIG en el año 1998 a escala 1:25000.

## Ficha técnica

- **Capa original:** `geonode:hidrogeo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_hidrogeo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hidrogeo)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 106
- **Extensión WGS84:** `[-69.643888, -18.059976, -67.461383, -14.655634]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrogeo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hidrogeo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hidrogeo`).
[^metadata]: Metadatos de geonode:hidrogeo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrogeo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hidrogeo/datapackage.json`).
