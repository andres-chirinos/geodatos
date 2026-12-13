---
type: "Dataset"
title: "Centros de Salud de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
description: "La Región Metropolitana del Departamento de La Paz cuenta con 192 centros de salud y hospitales públicos; 91.7% son de primer nivel, 4.7% de segundo nivel y 3.6% de tercer nivel, en el municipio de La Paz se concentra la mayor oferta hospitalaria donde existen 67 centros de salud de primer nivel; 5…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_centrosalud_lpz_0ad315ad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_centrosalud_lpz_0ad315ad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_centrosalud_lpz_0ad315ad/metadata.json"
    title: "Metadatos de geonode:metropoli_centrosalud_lpz_0ad315ad en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_centrosalud_lpz_0ad315ad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros de Salud de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
    alt_label:
      - "geonode:metropoli_centrosalud_lpz_0ad315ad"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_centrosalud_lpz_0ad315ad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_centrosalud_lpz_0ad315ad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3611
      sha256: "20eb9027a8eac3bdfd9ea5780614f0096149c6ffb0528726a3d756701c88df8d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_centrosalud_lpz_0ad315ad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2965
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_centrosalud_lpz_0ad315ad/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21023
      sha256: "cbc0e239d024f8fb1b5999c958a3df0f3e109296ad32960006de979077050b43"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_centrosalud_lpz_0ad315ad/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_centrosalud_lpz_0ad315ad/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_centrosalud_lpz_0ad315ad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.476905, -16.665292, -67.952243, -16.398871]
---

# Centros de Salud de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)

La Región Metropolitana del Departamento de La Paz cuenta con 192 centros de salud y hospitales públicos; 91.7% son de primer nivel, 4.7% de segundo nivel y 3.6% de tercer nivel, en el municipio de La Paz se concentra la mayor oferta hospitalaria donde existen 67 centros de salud de primer nivel; 5 hospitales de segundo nivel y 6 de tercer nivel. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_centrosalud_lpz_0ad315ad`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_centrosalud_lpz_0ad315ad`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_centrosalud_lpz_0ad315ad)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.476905, -16.665292, -67.952243, -16.398871]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_centrosalud_lpz_0ad315ad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_centrosalud_lpz_0ad315ad) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_centrosalud_lpz_0ad315ad`).
[^metadata]: Metadatos de geonode:metropoli_centrosalud_lpz_0ad315ad en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_centrosalud_lpz_0ad315ad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_centrosalud_lpz_0ad315ad/datapackage.json`).
