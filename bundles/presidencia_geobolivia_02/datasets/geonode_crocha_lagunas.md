---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Lagunas, Bolivia"
description: "El mapa muestra la georreferenciación y la información relevante de las lagunas del Plan Director de la Cuenca del Río Rocha, en el departamento de Cochabamba, a escala 1:250.000. Información del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_lagunas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_lagunas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_lagunas/metadata.json"
    title: "Metadatos de geonode:crocha_lagunas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_lagunas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Lagunas, Bolivia"
    alt_label:
      - "geonode:crocha_lagunas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crocha_lagunas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_lagunas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 105159
      sha256: "2122fa5054019e10e6a7c85221dfa6b3c59b22411b1a19f31225924d730018fc"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_lagunas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 217199
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_lagunas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38962
      sha256: "7c3acf9bcda945a55bfe1f3b5e433c8247a5c20e0f0424586db164efddbe2d2a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_lagunas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_lagunas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_lagunas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.5156, -17.734903, -65.60478, -17.229915]
---

# Plan Director Cuenca Río Rocha - Lagunas, Bolivia

El mapa muestra la georreferenciación y la información relevante de las lagunas del Plan Director de la Cuenca del Río Rocha, en el departamento de Cochabamba, a escala 1:250.000. Información del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:crocha_lagunas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crocha_lagunas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_lagunas)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 100
- **Extensión WGS84:** `[-66.5156, -17.734903, -65.60478, -17.229915]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_lagunas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_lagunas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_lagunas`).
[^metadata]: Metadatos de geonode:crocha_lagunas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_lagunas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_lagunas/datapackage.json`).
