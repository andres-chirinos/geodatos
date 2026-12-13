---
type: "Dataset"
title: "Productividad Anual de Biomasa en Bolivia (2017)"
description: "Información geoespacial de la productividad Anual de Biomasa en Bolivia (m3/km2/año), oferta en términos de combustible primario (leña, estiércol, bagazo). Elaborado por Proleña 2010. Información obtenida del Viceministerio de Electricidad y Energías Alternativas VMEEA de fecha 27 de noviembre 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_potencial_biomasa_8ee5c412"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_potencial_biomasa_8ee5c412)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_biomasa_8ee5c412/metadata.json"
    title: "Metadatos de geonode:potencial_biomasa_8ee5c412 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_biomasa_8ee5c412/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Productividad Anual de Biomasa en Bolivia (2017)"
    alt_label:
      - "geonode:potencial_biomasa_8ee5c412"
      - "geodatosbolivia_planificacion_geobolivia_geonode_potencial_biomasa_8ee5c412"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_potencial_biomasa_8ee5c412/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 49598
      sha256: "6a1baf2553d8258136b81e9ca5d99b0592a77457522bb07d42ea25225f75efc3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_potencial_biomasa_8ee5c412/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 98648
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_potencial_biomasa_8ee5c412/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43324
      sha256: "fc5dd164406011ed92f32207164a4d161cd73418a5b0ace1e1e718ed88756c3e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_biomasa_8ee5c412/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_biomasa_8ee5c412/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_biomasa_8ee5c412/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640762, -22.896133, -57.458096, -9.680567]
---

# Productividad Anual de Biomasa en Bolivia (2017)

Información geoespacial de la productividad Anual de Biomasa en Bolivia (m3/km2/año), oferta en términos de combustible primario (leña, estiércol, bagazo). Elaborado por Proleña 2010. Información obtenida del Viceministerio de Electricidad y Energías Alternativas VMEEA de fecha 27 de noviembre 2017.

## Ficha técnica

- **Capa original:** `geonode:potencial_biomasa_8ee5c412`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_potencial_biomasa_8ee5c412`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_potencial_biomasa_8ee5c412)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-69.640762, -22.896133, -57.458096, -9.680567]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_biomasa_8ee5c412/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_potencial_biomasa_8ee5c412) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_potencial_biomasa_8ee5c412`).
[^metadata]: Metadatos de geonode:potencial_biomasa_8ee5c412 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_biomasa_8ee5c412/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_potencial_biomasa_8ee5c412/datapackage.json`).
