---
type: "Dataset"
title: "Amenaza sequia patacamaya"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_patacamaya_e734d59b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_patacamaya_e734d59b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_patacamaya_e734d59b/metadata.json"
    title: "Metadatos de geonode:amenaza_sequia_patacamaya_e734d59b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_patacamaya_e734d59b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza sequia patacamaya"
    alt_label:
      - "geonode:amenaza_sequia_patacamaya_e734d59b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_patacamaya_e734d59b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_patacamaya_e734d59b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 96021
      sha256: "58a6e48e793754d62e6382e6be278613f44e4926291f4821ee071545344c61c8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_patacamaya_e734d59b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 259343
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_patacamaya_e734d59b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41740
      sha256: "9cd9b64dd232b2e720a417f83f22345b57922d46ac68cc3b3a37efeb13be2d4a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_patacamaya_e734d59b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_patacamaya_e734d59b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_patacamaya_e734d59b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.108479, -17.322229, -67.764683, -17.082369]
---

# Amenaza sequia patacamaya

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:amenaza_sequia_patacamaya_e734d59b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_patacamaya_e734d59b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_patacamaya_e734d59b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-68.108479, -17.322229, -67.764683, -17.082369]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_patacamaya_e734d59b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_patacamaya_e734d59b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_patacamaya_e734d59b`).
[^metadata]: Metadatos de geonode:amenaza_sequia_patacamaya_e734d59b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_patacamaya_e734d59b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_patacamaya_e734d59b/datapackage.json`).
