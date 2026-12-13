---
type: "Dataset"
title: "Mapa de Rios del Municipio de La Paz"
description: "El Municipio de La Paz cuenta con una red hidrográfica, donde se identifica los rios principales y afluentes que atraviesan el área urbana del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios_municipio_lapazwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rios_municipio_lapazwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_municipio_lapazwgs84/metadata.json"
    title: "Metadatos de geonode:rios_municipio_lapazwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_municipio_lapazwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Rios del Municipio de La Paz"
    alt_label:
      - "geonode:rios_municipio_lapazwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_rios_municipio_lapazwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rios_municipio_lapazwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 227143
      sha256: "1bf314b34b3677373a780d3afd29171eb8fa06fccaa8df33ce11bd7cc4af4712"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rios_municipio_lapazwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 518550
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rios_municipio_lapazwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 89841
      sha256: "4119a8f2fb9b0d2c6b16567a5fc34fb60834788b1c98a9e3bb0fa5b08dcb0ca2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_municipio_lapazwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_municipio_lapazwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_municipio_lapazwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.356144, -16.742275, -67.312581, -15.247925]
---

# Mapa de Rios del Municipio de La Paz

El Municipio de La Paz cuenta con una red hidrográfica, donde se identifica los rios principales y afluentes que atraviesan el área urbana del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:rios_municipio_lapazwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_rios_municipio_lapazwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios_municipio_lapazwgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 493
- **Extensión WGS84:** `[-68.356144, -16.742275, -67.312581, -15.247925]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_municipio_lapazwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rios_municipio_lapazwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios_municipio_lapazwgs84`).
[^metadata]: Metadatos de geonode:rios_municipio_lapazwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_municipio_lapazwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_municipio_lapazwgs84/datapackage.json`).
