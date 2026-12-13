---
type: "Dataset"
title: "Localización de Asientos Electorales - Elecciones Generales 2020_ Bolivia"
description: "El mapa muestra las localizaciones de los asientos electorales para las elecciones generales 2020 que se desarrollaran este domingo 18 de octubre del presente año, en todo el territorio nacional, haciendo un total 3.534 asientos. Un asiento electoral es el lugar o punto geográfico determinado, pudi…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asientos_06_10_2020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_asientos_06_10_2020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asientos_06_10_2020/metadata.json"
    title: "Metadatos de geonode:asientos_06_10_2020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asientos_06_10_2020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Asientos Electorales - Elecciones Generales 2020_ Bolivia"
    alt_label:
      - "geonode:asientos_06_10_2020"
      - "geodatosbolivia_presidencia_geobolivia_geonode_asientos_06_10_2020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asientos_06_10_2020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 247491
      sha256: "721faa26c84e0e227e33561902ca53766898dc9e3f6f76197dbce2d5e738f557"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asientos_06_10_2020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1102113
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asientos_06_10_2020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 86812
      sha256: "96b636d1b68a302787ec784552c0c00fa047fc16c2f4d093ad014605ad421cf3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asientos_06_10_2020/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asientos_06_10_2020/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asientos_06_10_2020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.563647, -22.806989, -57.70963, -10.05801]
---

# Localización de Asientos Electorales - Elecciones Generales 2020_ Bolivia

El mapa muestra las localizaciones de los asientos electorales para las elecciones generales 2020 que se desarrollaran este domingo 18 de octubre del presente año, en todo el territorio nacional, haciendo un total 3.534 asientos. Un asiento electoral es el lugar o punto geográfico determinado, pudiendo ser ciudad capital, ciudad intermedia o localidad, en el que se establece el servicio o facilitaciones físicas y legales necesarias para el ejercicio del sufragio, compuesto por notarías, recintos y mesas electorales. Información proporcionada por la Unidad de Geografía y Logística Electoral del Tribunal Supremo Electoral que es parte del Órgano Electoral Plurinacional de Bolivia en fecha 13 de octubre del 2020.

## Ficha técnica

- **Capa original:** `geonode:asientos_06_10_2020`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_asientos_06_10_2020`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asientos_06_10_2020)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3534
- **Extensión WGS84:** `[-69.563647, -22.806989, -57.70963, -10.05801]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asientos_06_10_2020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_asientos_06_10_2020) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asientos_06_10_2020`).
[^metadata]: Metadatos de geonode:asientos_06_10_2020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asientos_06_10_2020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asientos_06_10_2020/datapackage.json`).
