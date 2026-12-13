---
type: "Dataset"
title: "Áreas de Exploración petrolifera Bolivia"
description: "Información geoespacial de la distribución espacial de áreas de exploración petrolífera, en gran parte de los departamentos de La Paz, Beni y parte de Cochabamba, logrando volúmenes adicionales de hidrocarburos líquidos y gaseosos a través de una política de exploración agresiva en todo el territor…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areasexploracion_41a53ce0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areasexploracion_41a53ce0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasexploracion_41a53ce0/metadata.json"
    title: "Metadatos de geonode:areasexploracion_41a53ce0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasexploracion_41a53ce0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas de Exploración petrolifera Bolivia"
    alt_label:
      - "geonode:areasexploracion_41a53ce0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_areasexploracion_41a53ce0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areasexploracion_41a53ce0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6533
      sha256: "f631086338bb1cf28134d379aacf3d8c9d6716cb2b2a56dce06c9e29ffd1d724"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areasexploracion_41a53ce0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7136
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_areasexploracion_41a53ce0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28781
      sha256: "d17e0bb87cdda39515a4e038c4abd9c14cefb211666124e7d9952845990c0884"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasexploracion_41a53ce0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasexploracion_41a53ce0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasexploracion_41a53ce0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.444702, -16.310152, -66.333023, -13.883967]
---

# Áreas de Exploración petrolifera Bolivia

Información geoespacial de la distribución espacial de áreas de exploración petrolífera, en gran parte de los departamentos de La Paz, Beni y parte de Cochabamba, logrando volúmenes adicionales de hidrocarburos líquidos y gaseosos a través de una política de exploración agresiva en todo el territorio nacional; incentivando de este modo, la inversión para la exploración en áreas tradicionales y no tradicionales. Esta información fue elaborada por el Ministerio de Hidrocarburos por medio del proyecto "Evaluación Ambiental Estratégica en Bolivia", que realizó la recopilación de información geográfica de fuentes primarias (SERNAP, INRA, ABT, etc) e información secundaria (Instituciones públicas y privadas).

## Ficha técnica

- **Capa original:** `geonode:areasexploracion_41a53ce0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_areasexploracion_41a53ce0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areasexploracion_41a53ce0)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.444702, -16.310152, -66.333023, -13.883967]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasexploracion_41a53ce0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_areasexploracion_41a53ce0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_areasexploracion_41a53ce0`).
[^metadata]: Metadatos de geonode:areasexploracion_41a53ce0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasexploracion_41a53ce0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_areasexploracion_41a53ce0/datapackage.json`).
