---
type: "Dataset"
title: "Plan de Uso del Suelo (PLUS) - Límite Departamento Beni, Bolivia 2019"
description: "Se muestra el límite del departamento del Beni que fue utilizado en el desarrollo el Plan del Uso del Suelo (PLUS), este límite tiene carácter referencial, información obtenida del Viceministerio de Tierras a noviembre del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limite_beni_2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_limite_beni_2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_beni_2019/metadata.json"
    title: "Metadatos de geonode:limite_beni_2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_beni_2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan de Uso del Suelo (PLUS) - Límite Departamento Beni, Bolivia 2019"
    alt_label:
      - "geonode:limite_beni_2019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_limite_beni_2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limite_beni_2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 335700
      sha256: "f501c22d6e808c6c76deb2da1148897e5c186657f691d05c9a4a44bdddcf88c5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limite_beni_2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 637304
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limite_beni_2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 61585
      sha256: "f6eb7cb4ede953ea23d761d80d9891fb5e8c71750328f0b45b4a36543f48ec80"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_beni_2019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_beni_2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_beni_2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.563893, -17.166834, -61.515785, -10.380618]
---

# Plan de Uso del Suelo (PLUS) - Límite Departamento Beni, Bolivia 2019

Se muestra el límite del departamento del Beni que fue utilizado en el desarrollo el Plan del Uso del Suelo (PLUS), este límite tiene carácter referencial, información obtenida del Viceministerio de Tierras a noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:limite_beni_2019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_limite_beni_2019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limite_beni_2019)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.563893, -17.166834, -61.515785, -10.380618]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_beni_2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_limite_beni_2019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limite_beni_2019`).
[^metadata]: Metadatos de geonode:limite_beni_2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_beni_2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limite_beni_2019/datapackage.json`).
