---
type: "Dataset"
title: "Justiciakessleri"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_justiciakessleri_f95c7f44"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_justiciakessleri_f95c7f44)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciakessleri_f95c7f44/metadata.json"
    title: "Metadatos de geonode:justiciakessleri_f95c7f44 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciakessleri_f95c7f44/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Justiciakessleri"
    alt_label:
      - "geonode:justiciakessleri_f95c7f44"
      - "geodatosbolivia_planificacion_geobolivia_geonode_justiciakessleri_f95c7f44"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_justiciakessleri_f95c7f44/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22795
      sha256: "0898cdeb6d70eb2d11b730bda1a6ba3031e40af33a5e0b3eddfd2c7da1b2a6ab"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_justiciakessleri_f95c7f44/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 585250
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_justiciakessleri_f95c7f44/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 53004
      sha256: "54e4a630b1b3a0bdd49105dbb775fc4adff2ac6fff5840eaf8abb3311e49ee30"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciakessleri_f95c7f44/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciakessleri_f95c7f44/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciakessleri_f95c7f44/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.074994, -15.324998, -68.174994, -13.991664]
---

# Justiciakessleri

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:justiciakessleri_f95c7f44`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_justiciakessleri_f95c7f44`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_justiciakessleri_f95c7f44)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 668
- **Extensión WGS84:** `[-69.074994, -15.324998, -68.174994, -13.991664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciakessleri_f95c7f44/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_justiciakessleri_f95c7f44) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_justiciakessleri_f95c7f44`).
[^metadata]: Metadatos de geonode:justiciakessleri_f95c7f44 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciakessleri_f95c7f44/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciakessleri_f95c7f44/datapackage.json`).
