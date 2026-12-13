---
type: "Dataset"
title: "Ecorregiones de Bolivia (2006)"
description: "Información geoespacial de las áreas definidas en función a la altitud, identificando 17 ecorregiones que comparten gran mayoría de especies, dinámicas ecológicas y condiciones medioambientales similares. Elaborado por el Sistema Nacional de Información para el Desarrollo (SNID) del Ministerio de P…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ecoregiones_altitud_f9e5ee51"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ecoregiones_altitud_f9e5ee51)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ecoregiones_altitud_f9e5ee51/metadata.json"
    title: "Metadatos de geonode:ecoregiones_altitud_f9e5ee51 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ecoregiones_altitud_f9e5ee51/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ecorregiones de Bolivia (2006)"
    alt_label:
      - "geonode:ecoregiones_altitud_f9e5ee51"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ecoregiones_altitud_f9e5ee51"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ecoregiones_altitud_f9e5ee51/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 382478
      sha256: "01d910a910ac709ec1ec2c082db2219c282323339470f684a4c16d68b72bdc86"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ecoregiones_altitud_f9e5ee51/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1057243
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ecoregiones_altitud_f9e5ee51/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 191919
      sha256: "2bec9c5c76f14dee4c06455e45f94baf207890dad2cd91c7b88508018fa494fe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ecoregiones_altitud_f9e5ee51/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ecoregiones_altitud_f9e5ee51/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ecoregiones_altitud_f9e5ee51/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.651537, -22.905781, -57.454202, -9.656503]
---

# Ecorregiones de Bolivia (2006)

Información geoespacial de las áreas definidas en función a la altitud, identificando 17 ecorregiones que comparten gran mayoría de especies, dinámicas ecológicas y condiciones medioambientales similares. Elaborado por el Sistema Nacional de Información para el Desarrollo (SNID) del Ministerio de Planificación para el Desarrollo en el año 2006 a escala 1:5500000.

## Ficha técnica

- **Capa original:** `geonode:ecoregiones_altitud_f9e5ee51`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ecoregiones_altitud_f9e5ee51`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ecoregiones_altitud_f9e5ee51)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 61
- **Extensión WGS84:** `[-69.651537, -22.905781, -57.454202, -9.656503]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ecoregiones_altitud_f9e5ee51/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ecoregiones_altitud_f9e5ee51) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ecoregiones_altitud_f9e5ee51`).
[^metadata]: Metadatos de geonode:ecoregiones_altitud_f9e5ee51 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ecoregiones_altitud_f9e5ee51/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ecoregiones_altitud_f9e5ee51/datapackage.json`).
