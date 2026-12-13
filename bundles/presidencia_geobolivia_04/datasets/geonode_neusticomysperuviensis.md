---
type: "Dataset"
title: "neusticomysperuviensis"
description: "Capa vectorial geonode:neusticomysperuviensis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_neusticomysperuviensis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_neusticomysperuviensis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_neusticomysperuviensis/metadata.json"
    title: "Metadatos de geonode:neusticomysperuviensis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_neusticomysperuviensis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "neusticomysperuviensis"
    alt_label:
      - "geonode:neusticomysperuviensis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_neusticomysperuviensis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_neusticomysperuviensis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 151568
      sha256: "e1a47953e217e9b3b6d6ad84b6082e75d98a8b9312672d10b8fc7f4966709d01"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_neusticomysperuviensis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4385452
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_neusticomysperuviensis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 205515
      sha256: "a0ddc296684824bb79b1cb0cc512db8c8629b2d5d023d28beed15c5bfaf41aaa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_neusticomysperuviensis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_neusticomysperuviensis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_neusticomysperuviensis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.816661, -13.391664, -68.491661, -8.558331]
---

# neusticomysperuviensis

Capa vectorial geonode:neusticomysperuviensis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:neusticomysperuviensis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_neusticomysperuviensis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_neusticomysperuviensis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6404
- **Extensión WGS84:** `[-73.816661, -13.391664, -68.491661, -8.558331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_neusticomysperuviensis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_neusticomysperuviensis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_neusticomysperuviensis`).
[^metadata]: Metadatos de geonode:neusticomysperuviensis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_neusticomysperuviensis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_neusticomysperuviensis/datapackage.json`).
