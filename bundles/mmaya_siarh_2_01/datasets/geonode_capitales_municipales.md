---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha – Capitales Municipales"
description: "PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la ubicación y la información relevante de capitales Municipales, en el marco del Plan Director de la Cuenca Río Rocha."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capitales_municipales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_capitales_municipales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitales_municipales/metadata.json"
    title: "Metadatos de geonode:capitales_municipales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitales_municipales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha – Capitales Municipales"
    alt_label:
      - "geonode:capitales_municipales"
      - "geodatosbolivia_mmaya_siarh_2_geonode_capitales_municipales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capitales_municipales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6262
      sha256: "af8752167229e6a0b7156bff7d5828da1b5d24f44bb2ac015fc2207c176915cc"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capitales_municipales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11025
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capitales_municipales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24507
      sha256: "9f284a4279d224f1846a1dc7e55a17fae897dde3ce561bb23c9d95e6680d8d8a"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitales_municipales/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitales_municipales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitales_municipales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.354226, -17.811745, -65.699216, -17.338126]
---

# Plan Director Cuenca Río Rocha – Capitales Municipales

PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la ubicación y la información relevante de capitales Municipales, en el marco del Plan Director de la Cuenca Río Rocha.

## Ficha técnica

- **Capa original:** `geonode:capitales_municipales`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_capitales_municipales`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capitales_municipales)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-66.354226, -17.811745, -65.699216, -17.338126]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitales_municipales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_capitales_municipales) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capitales_municipales`).
[^metadata]: Metadatos de geonode:capitales_municipales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitales_municipales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capitales_municipales/datapackage.json`).
