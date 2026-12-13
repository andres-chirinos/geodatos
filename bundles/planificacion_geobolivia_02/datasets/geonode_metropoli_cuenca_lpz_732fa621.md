---
type: "Dataset"
title: "Cuencas Hidrográficas de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
description: "Información geoespacial de las cuencas hidrográficas de la Región Metropolitana del Departamento de La Paz que corresponde a la Cuenca fluvial del Amazonas y a la Cuenca cerrada del Altiplano. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado p…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_cuenca_lpz_732fa621"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_cuenca_lpz_732fa621)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_cuenca_lpz_732fa621/metadata.json"
    title: "Metadatos de geonode:metropoli_cuenca_lpz_732fa621 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_cuenca_lpz_732fa621/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuencas Hidrográficas de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
    alt_label:
      - "geonode:metropoli_cuenca_lpz_732fa621"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_cuenca_lpz_732fa621"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_cuenca_lpz_732fa621/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 327307
      sha256: "6d3009e0f8d551c55b0e1329f9362a5f6e55ff02336ffb22fc9773652cb13252"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_cuenca_lpz_732fa621/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 846491
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_cuenca_lpz_732fa621/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 72151
      sha256: "d8eff8abd29993d786e44a785eba1714c8298a1c025384163618e95d9d852768"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_cuenca_lpz_732fa621/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_cuenca_lpz_732fa621/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_cuenca_lpz_732fa621/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.725574, -16.917103, -67.619307, -15.496734]
---

# Cuencas Hidrográficas de la Región Metropolitana del Departamento de La Paz, Bolivia (2017)

Información geoespacial de las cuencas hidrográficas de la Región Metropolitana del Departamento de La Paz que corresponde a la Cuenca fluvial del Amazonas y a la Cuenca cerrada del Altiplano. Esta información fue obtenida del Atlas de la Región Metropolitana del Departamento de La Paz, elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:metropoli_cuenca_lpz_732fa621`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_cuenca_lpz_732fa621`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_cuenca_lpz_732fa621)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-68.725574, -16.917103, -67.619307, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_cuenca_lpz_732fa621/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_cuenca_lpz_732fa621) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_cuenca_lpz_732fa621`).
[^metadata]: Metadatos de geonode:metropoli_cuenca_lpz_732fa621 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_cuenca_lpz_732fa621/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_cuenca_lpz_732fa621/datapackage.json`).
