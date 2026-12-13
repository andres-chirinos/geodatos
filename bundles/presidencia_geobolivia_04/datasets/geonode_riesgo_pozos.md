---
type: "Dataset"
title: "Riesgo de Sequía Pozos de Agua_ Bolivia 2020"
description: "El mapa muestra los municipios que tienen riesgo alto y medio de sequía con pozos de agua en el territorio nacional. Información obtenida del Viceministerio de Defensa Civil de fecha 30 de agosto del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_pozos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_riesgo_pozos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_pozos/metadata.json"
    title: "Metadatos de geonode:riesgo_pozos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_pozos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo de Sequía Pozos de Agua_ Bolivia 2020"
    alt_label:
      - "geonode:riesgo_pozos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_riesgo_pozos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_pozos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2395314
      sha256: "5ed7e34ef0ed3264748dafa791f0758106f8f2e97fe52868c56b24c91d743d6c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_pozos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5615827
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_pozos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 347403
      sha256: "8686f38ee98714b85866c58e5129f3d62f64d1395d46596ea2cc6f986469f3f1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_pozos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_pozos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_pozos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.468521, -22.336825, -57.454434, -10.381218]
---

# Riesgo de Sequía Pozos de Agua_ Bolivia 2020

El mapa muestra los municipios que tienen riesgo alto y medio de sequía con pozos de agua en el territorio nacional. Información obtenida del Viceministerio de Defensa Civil de fecha 30 de agosto del 2020.

## Ficha técnica

- **Capa original:** `geonode:riesgo_pozos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_riesgo_pozos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_pozos)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 70
- **Extensión WGS84:** `[-69.468521, -22.336825, -57.454434, -10.381218]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_pozos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_riesgo_pozos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_riesgo_pozos`).
[^metadata]: Metadatos de geonode:riesgo_pozos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_pozos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_riesgo_pozos/datapackage.json`).
