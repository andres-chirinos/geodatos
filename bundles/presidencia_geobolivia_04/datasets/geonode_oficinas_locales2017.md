---
type: "Dataset"
title: "Localización de oficinas del SENASAG_ 2017"
description: "El mapa muestra las oficinas locales del Servicio Nacional de Sanidad Agropecuaria e Inocuidad Alimentaria (SENASAG) en el territorio nacional. Elaborado por SENASAG y actualizado a marzo del 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_locales2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oficinas_locales2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_locales2017/metadata.json"
    title: "Metadatos de geonode:oficinas_locales2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_locales2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de oficinas del SENASAG_ 2017"
    alt_label:
      - "geonode:oficinas_locales2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_oficinas_locales2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_locales2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11212
      sha256: "cafa8dba5e605865ac255a973f81c335b6f5238b313a1632eb3b5ec0ea6e4545"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_locales2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31973
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_locales2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26022
      sha256: "e40f16ed45c4b74d0c2a2f030f4861f46ce0ee1a56aefbcf30076821a36a0d51"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_locales2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_locales2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_locales2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.19089, -22.73039, -57.71082, -10.81637]
---

# Localización de oficinas del SENASAG_ 2017

El mapa muestra las oficinas locales del Servicio Nacional de Sanidad Agropecuaria e Inocuidad Alimentaria (SENASAG) en el territorio nacional. Elaborado por SENASAG y actualizado a marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:oficinas_locales2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_oficinas_locales2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_locales2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 119
- **Extensión WGS84:** `[-69.19089, -22.73039, -57.71082, -10.81637]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_locales2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oficinas_locales2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_locales2017`).
[^metadata]: Metadatos de geonode:oficinas_locales2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_locales2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_locales2017/datapackage.json`).
