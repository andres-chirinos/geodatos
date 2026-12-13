---
type: "Dataset"
title: "Localización de Totorales del Estado Plurinacional de Bolivia (2016)"
description: "Identificación de los totorales que se hallan alrededor del lago Titicaca, información actualizada por el Servicio Nacional de Hidrografia Naval, para fines de planificación."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_totoral_97a87fb9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_totoral_97a87fb9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_totoral_97a87fb9/metadata.json"
    title: "Metadatos de geonode:totoral_97a87fb9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_totoral_97a87fb9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Totorales del Estado Plurinacional de Bolivia (2016)"
    alt_label:
      - "geonode:totoral_97a87fb9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_totoral_97a87fb9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_totoral_97a87fb9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 352024
      sha256: "bd9edf2b75772d50703f23c13d5da4d82940b30594dcbfe4cb8725e4ec7b6f59"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_totoral_97a87fb9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1365633
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_totoral_97a87fb9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 98478
      sha256: "94bbc76915659563cbf783275d72f4184d28f38ca49d71114debc24240698452"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_totoral_97a87fb9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_totoral_97a87fb9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_totoral_97a87fb9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.034269, -16.820475, -68.568327, -15.246868]
---

# Localización de Totorales del Estado Plurinacional de Bolivia (2016)

Identificación de los totorales que se hallan alrededor del lago Titicaca, información actualizada por el Servicio Nacional de Hidrografia Naval, para fines de planificación.

## Ficha técnica

- **Capa original:** `geonode:totoral_97a87fb9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_totoral_97a87fb9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_totoral_97a87fb9)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2993
- **Extensión WGS84:** `[-70.034269, -16.820475, -68.568327, -15.246868]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_totoral_97a87fb9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_totoral_97a87fb9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_totoral_97a87fb9`).
[^metadata]: Metadatos de geonode:totoral_97a87fb9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_totoral_97a87fb9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_totoral_97a87fb9/datapackage.json`).
