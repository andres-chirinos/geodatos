---
type: "Dataset"
title: "Mapa de aptitud de los suelos del departamento de Santa Cruz, Bolivia 2011"
description: "Este mapa temático esta representado por patrones predominantes del uso de la tierra en relación a los recursos renovables y no renovables y los sistemas de producción desarrollados e identificados en la zona estudiada, con el fin de llenar el vacío y escasez de información a nivel departamental so…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aptitud_de_los_suelos_santacruz100"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aptitud_de_los_suelos_santacruz100)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aptitud_de_los_suelos_santacruz100/metadata.json"
    title: "Metadatos de geonode:aptitud_de_los_suelos_santacruz100 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aptitud_de_los_suelos_santacruz100/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de aptitud de los suelos del departamento de Santa Cruz, Bolivia 2011"
    alt_label:
      - "geonode:aptitud_de_los_suelos_santacruz100"
      - "geodatosbolivia_presidencia_geobolivia_geonode_aptitud_de_los_suelos_santacruz100"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aptitud_de_los_suelos_santacruz100/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 75240696
      sha256: "bb11bd19cf0ccc0aecb5230544ac1e737e2008b74fa0426dce38d94dc32a956c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aptitud_de_los_suelos_santacruz100/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 224653217
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_aptitud_de_los_suelos_santacruz100/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25139261
      sha256: "9780ec47dc0152199e70bab846545c6e4affef92b682dc81e2492443778f79bf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aptitud_de_los_suelos_santacruz100/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aptitud_de_los_suelos_santacruz100/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aptitud_de_los_suelos_santacruz100/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.838272, -20.469907, -57.453496, -13.4728]
---

# Mapa de aptitud de los suelos del departamento de Santa Cruz, Bolivia 2011

Este mapa temático esta representado por patrones predominantes del uso de la tierra en relación a los recursos renovables y no renovables y los sistemas de producción desarrollados e identificados en la zona estudiada, con el fin de llenar el vacío y escasez de información a nivel departamental  sobre la fisiografía y aptitud de uso del suelo. Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el año 2011 a escala 1:100000.

## Ficha técnica

- **Capa original:** `geonode:aptitud_de_los_suelos_santacruz100`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_aptitud_de_los_suelos_santacruz100`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aptitud_de_los_suelos_santacruz100)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16759
- **Extensión WGS84:** `[-64.838272, -20.469907, -57.453496, -13.4728]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aptitud_de_los_suelos_santacruz100/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_aptitud_de_los_suelos_santacruz100) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_aptitud_de_los_suelos_santacruz100`).
[^metadata]: Metadatos de geonode:aptitud_de_los_suelos_santacruz100 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aptitud_de_los_suelos_santacruz100/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_aptitud_de_los_suelos_santacruz100/datapackage.json`).
