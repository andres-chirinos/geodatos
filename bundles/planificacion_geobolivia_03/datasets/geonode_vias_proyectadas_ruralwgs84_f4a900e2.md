---
type: "Dataset"
title: "Proyectos Modelo para el área Rural del Municipio de La Paz"
description: "La estructuración y ocupación constituyen componentes fundamentales del Ordenamiento y Desarrollo para el área rural del Municipio de La Paz, este nuevo enfoque propone la proyección de vías que integren a todo el Municipio, conectando los centros poblados primarios de los distritos Zongo y Hampatu…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_proyectadas_ruralwgs84_f4a900e2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vias_proyectadas_ruralwgs84_f4a900e2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_proyectadas_ruralwgs84_f4a900e2/metadata.json"
    title: "Metadatos de geonode:vias_proyectadas_ruralwgs84_f4a900e2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_proyectadas_ruralwgs84_f4a900e2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos Modelo para el área Rural del Municipio de La Paz"
    alt_label:
      - "geonode:vias_proyectadas_ruralwgs84_f4a900e2"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vias_proyectadas_ruralwgs84_f4a900e2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_proyectadas_ruralwgs84_f4a900e2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11040
      sha256: "347edbc3c0c9d93d9f818bd72fb62cfc63e3cc14ac46fa5b4b2a9b558be3471d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_proyectadas_ruralwgs84_f4a900e2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20935
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_proyectadas_ruralwgs84_f4a900e2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27922
      sha256: "63dc8fe2a889e9623778ffc91c1876ed6de73a78877aeab8194c0b70ba3d4604"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_proyectadas_ruralwgs84_f4a900e2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_proyectadas_ruralwgs84_f4a900e2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_proyectadas_ruralwgs84_f4a900e2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.175623, -16.289853, -67.631844, -15.674135]
---

# Proyectos Modelo para el área Rural del Municipio de La Paz

La estructuración y ocupación constituyen componentes fundamentales del Ordenamiento y Desarrollo para el área rural del Municipio de La Paz, este nuevo enfoque propone la proyección de vías que integren a todo el Municipio, conectando los centros poblados primarios de los distritos Zongo y Hampaturi con áreas urbanas consolidadas de la ciudad que permitirán la dinamización del flujo socioeconómico en toda la región, aprovechando las potencialidades y vocaciones de los sectores productivos, sociales y culturales del área rural. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:vias_proyectadas_ruralwgs84_f4a900e2`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vias_proyectadas_ruralwgs84_f4a900e2`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_proyectadas_ruralwgs84_f4a900e2)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-68.175623, -16.289853, -67.631844, -15.674135]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_proyectadas_ruralwgs84_f4a900e2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vias_proyectadas_ruralwgs84_f4a900e2) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_proyectadas_ruralwgs84_f4a900e2`).
[^metadata]: Metadatos de geonode:vias_proyectadas_ruralwgs84_f4a900e2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_proyectadas_ruralwgs84_f4a900e2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_proyectadas_ruralwgs84_f4a900e2/datapackage.json`).
