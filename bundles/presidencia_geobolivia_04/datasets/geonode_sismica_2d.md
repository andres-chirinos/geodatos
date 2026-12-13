---
type: "Dataset"
title: "Localización de Líneas Sísmicas 2D YPFB_ Bolivia"
description: "El mapa muestra la localización de Líneas Sísmica 2D recopiladas de la base de datos histórico del Sistema Catastro Hidrocarburífero del Estado Plurinacional de Bolivia. Esta información proviene de la Infraestructura de Datos Espaciales de Hidrocarburos de Yacimientos Petrolíferos Fiscales Bolivia…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sismica_2d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sismica_2d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismica_2d/metadata.json"
    title: "Metadatos de geonode:sismica_2d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismica_2d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Líneas Sísmicas 2D YPFB_ Bolivia"
    alt_label:
      - "geonode:sismica_2d"
      - "geodatosbolivia_presidencia_geobolivia_geonode_sismica_2d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sismica_2d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 204948
      sha256: "954b9a11256e770e3f8bcd2338a89125715c78ae24546a0af883c6703c72fa0a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sismica_2d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1027899
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sismica_2d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 121229
      sha256: "0d5b1daf52b1a5059888ca264371ce335028dce56583a4538c958c702a8e723e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismica_2d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismica_2d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismica_2d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.559879, -22.40036, -58.420435, -10.943121]
---

# Localización de Líneas Sísmicas 2D YPFB_ Bolivia

El mapa muestra la localización de Líneas Sísmica 2D recopiladas de la base de datos histórico del Sistema Catastro Hidrocarburífero del Estado Plurinacional de Bolivia. Esta información proviene de la Infraestructura de Datos Espaciales de Hidrocarburos de Yacimientos Petrolíferos Fiscales Bolivianos - YPFB.

## Ficha técnica

- **Capa original:** `geonode:sismica_2d`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_sismica_2d`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sismica_2d)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2943
- **Extensión WGS84:** `[-69.559879, -22.40036, -58.420435, -10.943121]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismica_2d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sismica_2d) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sismica_2d`).
[^metadata]: Metadatos de geonode:sismica_2d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismica_2d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismica_2d/datapackage.json`).
