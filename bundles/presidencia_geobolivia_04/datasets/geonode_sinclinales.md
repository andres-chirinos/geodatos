---
type: "Dataset"
title: "Mapa de sinclinales de Bolivia, 2000"
description: "El mapa identifica la formación y localización de los sinclinales que cubren el territorio nacional, cuya formación corresponde a la parte cóncava de un pliegue de la corteza terrestre debido a las fuerzas de compresión de un movimiento orogénico, cuyos estratos convergen hacia abajo, es decir en f…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sinclinales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sinclinales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sinclinales/metadata.json"
    title: "Metadatos de geonode:sinclinales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sinclinales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de sinclinales de Bolivia, 2000"
    alt_label:
      - "geonode:sinclinales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_sinclinales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sinclinales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 404288
      sha256: "955e609022693a74a6ed7740f1f0b923d57b1c1ab4f53144101a14ed5ee69f63"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sinclinales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1067979
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sinclinales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 144604
      sha256: "4abf99f4ec20007c1b7a0f65280072fb8c63c67747d418ce1e3053daee84e217"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sinclinales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sinclinales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sinclinales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.316539, -22.635143, -57.895308, -13.525727]
---

# Mapa de sinclinales de Bolivia, 2000

El mapa identifica la formación y localización de los sinclinales que cubren el territorio nacional,  cuya formación corresponde a la parte cóncava de un pliegue de la corteza terrestre debido a las fuerzas de compresión de un movimiento orogénico, cuyos estratos convergen hacia abajo, es decir en forma de cuenca. Los nombres de sus partes son similares a los del anticlinal: flancos y charnela o cuenca sinclinal.  Elaborado por el Servicio Nacional de Geología y Técnico de Minas  (SERGEOTECMIN) en el año 2000 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:sinclinales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_sinclinales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sinclinales)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1179
- **Extensión WGS84:** `[-69.316539, -22.635143, -57.895308, -13.525727]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sinclinales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sinclinales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sinclinales`).
[^metadata]: Metadatos de geonode:sinclinales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sinclinales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sinclinales/datapackage.json`).
