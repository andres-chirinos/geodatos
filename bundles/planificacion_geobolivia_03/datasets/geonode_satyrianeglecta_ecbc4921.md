---
type: "Dataset"
title: "Satyrianeglecta"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_satyrianeglecta_ecbc4921"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_satyrianeglecta_ecbc4921)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_satyrianeglecta_ecbc4921/metadata.json"
    title: "Metadatos de geonode:satyrianeglecta_ecbc4921 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_satyrianeglecta_ecbc4921/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Satyrianeglecta"
    alt_label:
      - "geonode:satyrianeglecta_ecbc4921"
      - "geodatosbolivia_planificacion_geobolivia_geonode_satyrianeglecta_ecbc4921"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_satyrianeglecta_ecbc4921/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4388
      sha256: "032cca9de03299fb5e0e9a792a35389053d1f9c6225d05becf97c3f2434a6f36"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_satyrianeglecta_ecbc4921/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33507
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_satyrianeglecta_ecbc4921/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21741
      sha256: "7e8395587f86811198cb14e86dc0801aff7eb5c52baa2cffc3e4afa74582e6cd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_satyrianeglecta_ecbc4921/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_satyrianeglecta_ecbc4921/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_satyrianeglecta_ecbc4921/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.349994, -15.291664, -68.066661, -14.999998]
---

# Satyrianeglecta

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:satyrianeglecta_ecbc4921`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_satyrianeglecta_ecbc4921`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_satyrianeglecta_ecbc4921)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 68
- **Extensión WGS84:** `[-68.349994, -15.291664, -68.066661, -14.999998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_satyrianeglecta_ecbc4921/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_satyrianeglecta_ecbc4921) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_satyrianeglecta_ecbc4921`).
[^metadata]: Metadatos de geonode:satyrianeglecta_ecbc4921 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_satyrianeglecta_ecbc4921/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_satyrianeglecta_ecbc4921/datapackage.json`).
