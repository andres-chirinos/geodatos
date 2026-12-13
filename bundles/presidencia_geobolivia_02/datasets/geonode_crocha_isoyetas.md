---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Isoyetas, Bolivia"
description: "El mapa muestra las isoyetas que se hallan en la Cuenca del Río Rocha del departamento de Cochabamba, que van de 350 a 1250 milímetros. La isoyeta o isohieta es una isolínea que une los puntos en un plano cartográfico que presentan la misma precipitación en la unidad de tiempo considerada, informac…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_isoyetas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_isoyetas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_isoyetas/metadata.json"
    title: "Metadatos de geonode:crocha_isoyetas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_isoyetas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Isoyetas, Bolivia"
    alt_label:
      - "geonode:crocha_isoyetas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crocha_isoyetas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_isoyetas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 48439
      sha256: "52973c23bfeb2f10dfa4f3fa997cc3c4421dedcd8e960827302853501ad25e07"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_isoyetas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 99283
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_isoyetas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 68721
      sha256: "5f65a2834fbde4463f5df31f1acaa1d64799d4b334777699975830bd276fe3cd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_isoyetas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_isoyetas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_isoyetas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.562626, -17.918597, -65.548783, -17.203112]
---

# Plan Director Cuenca Río Rocha - Isoyetas, Bolivia

El mapa muestra las isoyetas que se hallan en la Cuenca del Río Rocha del departamento de Cochabamba, que van de 350 a 1250 milímetros. La isoyeta o isohieta es una isolínea que une los puntos en un plano cartográfico que presentan la misma precipitación en la unidad de tiempo considerada, información del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:crocha_isoyetas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crocha_isoyetas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_isoyetas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 76
- **Extensión WGS84:** `[-66.562626, -17.918597, -65.548783, -17.203112]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_isoyetas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_isoyetas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_isoyetas`).
[^metadata]: Metadatos de geonode:crocha_isoyetas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_isoyetas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_isoyetas/datapackage.json`).
