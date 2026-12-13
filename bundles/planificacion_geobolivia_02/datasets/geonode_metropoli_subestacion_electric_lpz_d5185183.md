---
type: "Dataset"
title: "Subestaciones Eléctricas de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
description: "Información geoespacial de la distribución de sub-estaciones eléctricas en la Región Metropolitana, instalaciones destinadas a derivar circuitos de potencia y a modificar y establecer los niveles de tensión de cada infraestructura eléctrica, facilitando el transporte y distribución de la energía el…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_subestacion_electric_lpz_d5185183"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_subestacion_electric_lpz_d5185183)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_subestacion_electric_lpz_d5185183/metadata.json"
    title: "Metadatos de geonode:metropoli_subestacion_electric_lpz_d5185183 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_subestacion_electric_lpz_d5185183/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Subestaciones Eléctricas de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
    alt_label:
      - "geonode:metropoli_subestacion_electric_lpz_d5185183"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_subestacion_electric_lpz_d5185183"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_subestacion_electric_lpz_d5185183/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6593
      sha256: "aee2c70894fbf129991ca38ac92bef40d2c578d76cc0e970852f1e420ad1315a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_subestacion_electric_lpz_d5185183/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18913
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_subestacion_electric_lpz_d5185183/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21593
      sha256: "01ac4c98fd625fde3e277582c1de66e296135c7476438b574553ae107fd2be2d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_subestacion_electric_lpz_d5185183/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_subestacion_electric_lpz_d5185183/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_subestacion_electric_lpz_d5185183/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.67653, -16.888456, -67.513556, -15.503886]
---

# Subestaciones Eléctricas de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)

Información geoespacial de la distribución de sub-estaciones eléctricas en la Región Metropolitana, instalaciones destinadas a derivar circuitos de potencia y a modificar y establecer los niveles de tensión de cada infraestructura eléctrica, facilitando el transporte y distribución de la energía eléctrica de cada región. Elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_subestacion_electric_lpz_d5185183`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_subestacion_electric_lpz_d5185183`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_subestacion_electric_lpz_d5185183)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 53
- **Extensión WGS84:** `[-68.67653, -16.888456, -67.513556, -15.503886]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_subestacion_electric_lpz_d5185183/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_subestacion_electric_lpz_d5185183) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_subestacion_electric_lpz_d5185183`).
[^metadata]: Metadatos de geonode:metropoli_subestacion_electric_lpz_d5185183 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_subestacion_electric_lpz_d5185183/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_subestacion_electric_lpz_d5185183/datapackage.json`).
