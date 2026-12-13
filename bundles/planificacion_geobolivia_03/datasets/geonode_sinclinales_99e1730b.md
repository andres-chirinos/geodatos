---
type: "Dataset"
title: "Sinclinales de Bolivia (2000)"
description: "Información geoespacial de la identificación la formación y localización de los sinclinales que cubren el territorio nacional, cuya formación corresponde a la parte cóncava de un pliegue de la corteza terrestre debido a las fuerzas de compresión de un movimiento orogénico, cuyos estratos convergen…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sinclinales_99e1730b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_sinclinales_99e1730b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sinclinales_99e1730b/metadata.json"
    title: "Metadatos de geonode:sinclinales_99e1730b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sinclinales_99e1730b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sinclinales de Bolivia (2000)"
    alt_label:
      - "geonode:sinclinales_99e1730b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_sinclinales_99e1730b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sinclinales_99e1730b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 399870
      sha256: "334357b40c1bf3af4294cbc27ea65e1bc288c49ea93ac97f18b9ff4fdbd67537"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sinclinales_99e1730b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1085736
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sinclinales_99e1730b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 144604
      sha256: "4abf99f4ec20007c1b7a0f65280072fb8c63c67747d418ce1e3053daee84e217"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sinclinales_99e1730b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sinclinales_99e1730b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sinclinales_99e1730b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.316539, -22.635143, -57.895308, -13.525727]
---

# Sinclinales de Bolivia (2000)

Información geoespacial de la identificación la formación y localización de los sinclinales que cubren el territorio nacional, cuya formación corresponde a la parte cóncava de un pliegue de la corteza terrestre debido a las fuerzas de compresión de un movimiento orogénico, cuyos estratos convergen hacia abajo, es decir en forma de cuenca. Los nombres de sus partes son similares a los del anticlinal: flancos y charnela o cuenca sinclinal. Elaborado por el Servicio Nacional de Geología y Técnico de Minas (SERGEOTECMIN) en el año 2000 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:sinclinales_99e1730b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_sinclinales_99e1730b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sinclinales_99e1730b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1179
- **Extensión WGS84:** `[-69.316539, -22.635143, -57.895308, -13.525727]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sinclinales_99e1730b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_sinclinales_99e1730b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sinclinales_99e1730b`).
[^metadata]: Metadatos de geonode:sinclinales_99e1730b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sinclinales_99e1730b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sinclinales_99e1730b/datapackage.json`).
