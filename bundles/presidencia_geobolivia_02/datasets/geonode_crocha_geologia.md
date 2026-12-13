---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Geología, Bolivia"
description: "El mapa muestra la georreferenciación y la información relevante de la geología del área del Plan Director de la Cuenca del Río Rocha a escala 1:50.000, con datos del Servicio Nacional de Geología y Técnico de Minas (SERGEOTECMIN), información obtenida del Viceministerio de Recursos Hídricos y Rieg…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_geologia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_geologia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_geologia/metadata.json"
    title: "Metadatos de geonode:crocha_geologia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_geologia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Geología, Bolivia"
    alt_label:
      - "geonode:crocha_geologia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crocha_geologia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_geologia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1543673
      sha256: "abecf72947e60f9b3acc4dcb428b6867eea7cdac39972686fe7c97a21767f661"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_geologia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4870323
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_geologia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 479103
      sha256: "7e5b1ed3f8b9f09eba7fb822dafa183e5a46256b0831076f54f60cab51f6e852"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_geologia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_geologia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_geologia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.535995, -17.870166, -65.581244, -17.231791]
---

# Plan Director Cuenca Río Rocha - Geología, Bolivia

El mapa muestra la georreferenciación y la información relevante de la geología del área del Plan Director de la Cuenca del Río Rocha a escala 1:50.000, con datos del Servicio Nacional de Geología y Técnico de Minas (SERGEOTECMIN), información obtenida del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:crocha_geologia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crocha_geologia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_geologia)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 517
- **Extensión WGS84:** `[-66.535995, -17.870166, -65.581244, -17.231791]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_geologia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_geologia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_geologia`).
[^metadata]: Metadatos de geonode:crocha_geologia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_geologia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_geologia/datapackage.json`).
