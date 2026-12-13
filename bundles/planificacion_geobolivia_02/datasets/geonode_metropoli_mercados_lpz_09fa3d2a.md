---
type: "Dataset"
title: "Mercados de Abasto de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
description: "La Región Metropolitana del Departamento de La Paz cuenta con 131 mercados de abasto, 84 están en el Municipio de La Paz, 46 en El Alto y 1 en Viacha, esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificació…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_mercados_lpz_09fa3d2a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_mercados_lpz_09fa3d2a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_mercados_lpz_09fa3d2a/metadata.json"
    title: "Metadatos de geonode:metropoli_mercados_lpz_09fa3d2a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_mercados_lpz_09fa3d2a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mercados de Abasto de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
    alt_label:
      - "geonode:metropoli_mercados_lpz_09fa3d2a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_mercados_lpz_09fa3d2a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_mercados_lpz_09fa3d2a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12151
      sha256: "64ab48dc258b2363b723cf98f0eb4ceab9dd242963dd0417fffc0872567fcf9c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_mercados_lpz_09fa3d2a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 42764
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_mercados_lpz_09fa3d2a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25569
      sha256: "e23432e1d2564a9f5163030fa85966ba441b20d184840b8dfc5322a1e85e9b35"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_mercados_lpz_09fa3d2a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_mercados_lpz_09fa3d2a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_mercados_lpz_09fa3d2a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.302044, -16.654679, -68.04861, -16.456727]
---

# Mercados de Abasto de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)

La Región Metropolitana del Departamento de La Paz cuenta con 131 mercados de abasto, 84 están en el Municipio de La Paz, 46 en El Alto y 1 en Viacha, esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_mercados_lpz_09fa3d2a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_mercados_lpz_09fa3d2a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_mercados_lpz_09fa3d2a)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 131
- **Extensión WGS84:** `[-68.302044, -16.654679, -68.04861, -16.456727]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_mercados_lpz_09fa3d2a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_mercados_lpz_09fa3d2a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_mercados_lpz_09fa3d2a`).
[^metadata]: Metadatos de geonode:metropoli_mercados_lpz_09fa3d2a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_mercados_lpz_09fa3d2a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_mercados_lpz_09fa3d2a/datapackage.json`).
