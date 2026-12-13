---
type: "Dataset"
title: "Mapa de anticlinales de Bolivia, 2000"
description: "Este mapa identifica la formación y localización de los anticlinales del territorio nacional, deformaciones en pliegue formadas en rocas dispuestas en estratos que resultan de esfuerzos tectónicos en gran parte de la Faja Subandina, Cordillera Oriental, Altiplano y la Cordillera occidental. Elabora…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_anticlinales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_anticlinales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_anticlinales/metadata.json"
    title: "Metadatos de geonode:anticlinales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_anticlinales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de anticlinales de Bolivia, 2000"
    alt_label:
      - "geonode:anticlinales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_anticlinales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_anticlinales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 940111
      sha256: "093adb647714db50cefd441e14069c7ad8a0727dcc36c521540496e78c84f914"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_anticlinales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2115609
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_anticlinales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 144392
      sha256: "e6fcb0419359609f74002ca0ab18db7ef8b17922ec104af6834b8892e5648e06"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_anticlinales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_anticlinales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_anticlinales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.326506, -22.873046, -58.199047, -13.490151]
---

# Mapa de anticlinales de Bolivia, 2000

Este mapa  identifica la formación y localización  de los anticlinales del territorio nacional,  deformaciones  en pliegue formadas en rocas dispuestas en estratos que resultan de esfuerzos tectónicos en gran parte de la  Faja Subandina, Cordillera Oriental, Altiplano y la Cordillera occidental. Elaborado por el Servicio Nacional de Geología y Técnico de Minas  (SERGEOTECMIN) en el año 2000 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:anticlinales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_anticlinales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_anticlinales)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1195
- **Extensión WGS84:** `[-69.326506, -22.873046, -58.199047, -13.490151]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_anticlinales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_anticlinales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_anticlinales`).
[^metadata]: Metadatos de geonode:anticlinales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_anticlinales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_anticlinales/datapackage.json`).
