---
type: "Dataset"
title: "Mapa de unidades geomorfológicas de la cuenca del altiplano del departamento de La Paz, 1998"
description: "Este mapa tematico muestra las unidades geomorfológicas de la cuenca del Altiplano del departamento de La Paz, en la cual se identifica tres unidades geomorfológicas principales: montaña, colinas y planicies. Proyecto de Zonificación Agroecológica y Establecimiento de una Base de Datos y Red de Sis…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_uniter"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_uniter)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uniter/metadata.json"
    title: "Metadatos de geonode:uniter en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uniter/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de unidades geomorfológicas de la cuenca del altiplano del departamento de La Paz, 1998"
    alt_label:
      - "geonode:uniter"
      - "geodatosbolivia_presidencia_geobolivia_geonode_uniter"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_uniter/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 904394
      sha256: "b784dbdac996bf711be92e02d066865291c3ba4775109e902ef2033d173f8a41"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_uniter/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2825966
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_uniter/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 366992
      sha256: "94db9c41a1f7cd9d4f7d91bcc66f70cfdb5322bc58a76fb68b40ade19d377ac7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uniter/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uniter/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uniter/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643858, -18.060116, -67.461403, -14.655476]
---

# Mapa de unidades geomorfológicas de la cuenca del altiplano del departamento de La Paz, 1998

Este mapa tematico muestra las unidades geomorfológicas de la cuenca del Altiplano del departamento de La Paz, en la cual se identifica tres unidades geomorfológicas principales: montaña, colinas y planicies. Proyecto de Zonificación Agroecológica y Establecimiento de una Base de Datos y Red de Sistema de Información Geográfica en Bolivia - ZONISIG, en el año 1998.

## Ficha técnica

- **Capa original:** `geonode:uniter`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_uniter`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_uniter)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 331
- **Extensión WGS84:** `[-69.643858, -18.060116, -67.461403, -14.655476]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uniter/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_uniter) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_uniter`).
[^metadata]: Metadatos de geonode:uniter en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uniter/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_uniter/datapackage.json`).
