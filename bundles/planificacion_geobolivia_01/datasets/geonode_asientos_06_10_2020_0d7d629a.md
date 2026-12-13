---
type: "Dataset"
title: "Localización de Asientos Electorales - Elecciones Generales 2020, Bolivia"
description: "Información geoespacial de las localizaciones de los asientos electorales para las elecciones generales 2020 que se desarrollaran este domingo 18 de octubre del presente año, en todo el territorio nacional, haciendo un total 3.534 asientos. Un asiento electoral es el lugar o punto geográfico determ…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asientos_06_10_2020_0d7d629a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_asientos_06_10_2020_0d7d629a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asientos_06_10_2020_0d7d629a/metadata.json"
    title: "Metadatos de geonode:asientos_06_10_2020_0d7d629a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asientos_06_10_2020_0d7d629a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Asientos Electorales - Elecciones Generales 2020, Bolivia"
    alt_label:
      - "geonode:asientos_06_10_2020_0d7d629a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_asientos_06_10_2020_0d7d629a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asientos_06_10_2020_0d7d629a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 228296
      sha256: "2c6e785c813a9dade5a8d1620410d5657cd12ab7c080f022a4b6827b55bbec78"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asientos_06_10_2020_0d7d629a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1157550
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_asientos_06_10_2020_0d7d629a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 86812
      sha256: "96b636d1b68a302787ec784552c0c00fa047fc16c2f4d093ad014605ad421cf3"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asientos_06_10_2020_0d7d629a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asientos_06_10_2020_0d7d629a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asientos_06_10_2020_0d7d629a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.563647, -22.806989, -57.70963, -10.05801]
---

# Localización de Asientos Electorales - Elecciones Generales 2020, Bolivia

Información geoespacial de las localizaciones de los asientos electorales para las elecciones generales 2020 que se desarrollaran este domingo 18 de octubre del presente año, en todo el territorio nacional, haciendo un total 3.534 asientos. Un asiento electoral es el lugar o punto geográfico determinado, pudiendo ser ciudad capital, ciudad intermedia o localidad, en el que se establece el servicio o facilitaciones físicas y legales necesarias para el ejercicio del sufragio, compuesto por notarías, recintos y mesas electorales. Información proporcionada por la Unidad de Geografía y Logística Electoral del Tribunal Supremo Electoral que es parte del Órgano Electoral Plurinacional de Bolivia en fecha 13 de octubre del 2020.

## Ficha técnica

- **Capa original:** `geonode:asientos_06_10_2020_0d7d629a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_asientos_06_10_2020_0d7d629a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asientos_06_10_2020_0d7d629a)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3534
- **Extensión WGS84:** `[-69.563647, -22.806989, -57.70963, -10.05801]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asientos_06_10_2020_0d7d629a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_asientos_06_10_2020_0d7d629a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_asientos_06_10_2020_0d7d629a`).
[^metadata]: Metadatos de geonode:asientos_06_10_2020_0d7d629a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asientos_06_10_2020_0d7d629a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_asientos_06_10_2020_0d7d629a/datapackage.json`).
