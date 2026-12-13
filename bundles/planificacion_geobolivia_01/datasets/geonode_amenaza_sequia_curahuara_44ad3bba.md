---
type: "Dataset"
title: "Amenaza sequia curahuara"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_curahuara_44ad3bba"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_curahuara_44ad3bba)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_curahuara_44ad3bba/metadata.json"
    title: "Metadatos de geonode:amenaza_sequia_curahuara_44ad3bba en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_curahuara_44ad3bba/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza sequia curahuara"
    alt_label:
      - "geonode:amenaza_sequia_curahuara_44ad3bba"
      - "geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_curahuara_44ad3bba"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_curahuara_44ad3bba/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 41177
      sha256: "016caf46d8c1f74bfef26bc10fc7932b54085b1360ba26a6e883fead0c8df0a1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_curahuara_44ad3bba/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 109205
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_curahuara_44ad3bba/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36440
      sha256: "b563b2db0338a733e46d643c89b0485c55601b31b7233e8a03a88790d85d1798"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_curahuara_44ad3bba/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_curahuara_44ad3bba/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_curahuara_44ad3bba/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.141271, -18.267692, -68.289231, -17.590064]
---

# Amenaza sequia curahuara

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:amenaza_sequia_curahuara_44ad3bba`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_curahuara_44ad3bba`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_curahuara_44ad3bba)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-69.141271, -18.267692, -68.289231, -17.590064]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_curahuara_44ad3bba/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_curahuara_44ad3bba) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_sequia_curahuara_44ad3bba`).
[^metadata]: Metadatos de geonode:amenaza_sequia_curahuara_44ad3bba en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_curahuara_44ad3bba/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_sequia_curahuara_44ad3bba/datapackage.json`).
