---
type: "Dataset"
title: "Plan Director Cuenca Río Grande - Estaciones Hidrométricas"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información de Estaciones Hidrométricas en la Cuenca del Plan Director del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_hidrometricas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_estaciones_hidrometricas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_hidrometricas/metadata.json"
    title: "Metadatos de geonode:estaciones_hidrometricas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_hidrometricas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Grande - Estaciones Hidrométricas"
    alt_label:
      - "geonode:estaciones_hidrometricas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_estaciones_hidrometricas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_hidrometricas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10162
      sha256: "5dbb7f7324c9ea836a729ebc5f8cdb6330702619b597ed8f0b3c58dde907a605"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_hidrometricas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20181
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_hidrometricas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27747
      sha256: "66f7dc4064497b3058ca275c69d933259b1b9b02f1957dd5246f14539c0ae7be"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_hidrometricas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_hidrometricas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_hidrometricas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.815834, -19.7012, -62.783695, -17.333334]
---

# Plan Director Cuenca Río Grande - Estaciones Hidrométricas

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información de Estaciones Hidrométricas en la Cuenca del Plan Director del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:estaciones_hidrometricas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_estaciones_hidrometricas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_hidrometricas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-66.815834, -19.7012, -62.783695, -17.333334]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_hidrometricas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_estaciones_hidrometricas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_hidrometricas`).
[^metadata]: Metadatos de geonode:estaciones_hidrometricas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_hidrometricas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_hidrometricas/datapackage.json`).
