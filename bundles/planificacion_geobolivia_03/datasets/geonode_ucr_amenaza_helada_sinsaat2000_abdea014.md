---
type: "Dataset"
title: "Amenaza de heladas (2000)"
description: "Información geoespacial de la probabilidad de ocurrencia de heladas en el territorio nacional, fenómeno que se presenta cuando la temperatura desciende por debajo del punto de congelamiento. Probabilidad que se expresa en días/año de ocurrencia, en base a datos registrados en estaciones meteorológi…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ucr_amenaza_helada_sinsaat2000_abdea014"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ucr_amenaza_helada_sinsaat2000_abdea014)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_amenaza_helada_sinsaat2000_abdea014/metadata.json"
    title: "Metadatos de geonode:ucr_amenaza_helada_sinsaat2000_abdea014 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_amenaza_helada_sinsaat2000_abdea014/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza de heladas (2000)"
    alt_label:
      - "geonode:ucr_amenaza_helada_sinsaat2000_abdea014"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ucr_amenaza_helada_sinsaat2000_abdea014"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ucr_amenaza_helada_sinsaat2000_abdea014/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 163302
      sha256: "dc87d7d9db2ee3bb557f68342fd0d6d2bd3ac164906c93387b5344d371cc38e3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ucr_amenaza_helada_sinsaat2000_abdea014/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 362190
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ucr_amenaza_helada_sinsaat2000_abdea014/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 71800
      sha256: "5eb1d035e9ca6132b61dc5c45f1b34d73897cfc094deede47e9c8fa3a9a78ef5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_amenaza_helada_sinsaat2000_abdea014/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_amenaza_helada_sinsaat2000_abdea014/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_amenaza_helada_sinsaat2000_abdea014/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642155, -22.906144, -57.451225, -9.674005]
---

# Amenaza de heladas (2000)

Información geoespacial de la probabilidad de ocurrencia de heladas en el territorio nacional, fenómeno que se presenta cuando la temperatura desciende por debajo del punto de congelamiento. Probabilidad que se expresa en días/año de ocurrencia, en base a datos registrados en estaciones meteorológicas. Publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad de Contingencia Rural (UCR) con datos del Sistema Nacional de Seguridad Alimentaria Alerta Temprana - SINSAAT del año 2000 a escala 1:5500000.

## Ficha técnica

- **Capa original:** `geonode:ucr_amenaza_helada_sinsaat2000_abdea014`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ucr_amenaza_helada_sinsaat2000_abdea014`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ucr_amenaza_helada_sinsaat2000_abdea014)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-69.642155, -22.906144, -57.451225, -9.674005]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_amenaza_helada_sinsaat2000_abdea014/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ucr_amenaza_helada_sinsaat2000_abdea014) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ucr_amenaza_helada_sinsaat2000_abdea014`).
[^metadata]: Metadatos de geonode:ucr_amenaza_helada_sinsaat2000_abdea014 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_amenaza_helada_sinsaat2000_abdea014/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_amenaza_helada_sinsaat2000_abdea014/datapackage.json`).
