---
type: "Dataset"
title: "Actividad Económica en el Municipio de La Paz"
description: "Información geoespacial de la actividad económica a partir de un eje central y sus ramificaciones, que son elementos ordenadores del tejido urbano. En la ciudad existe una red comercial de importancia urbana conformada por mercados, ferias establecidas y de funcionamiento permanente, comercio en ví…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_actividad_economicawgs84_c7ea6fac"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_actividad_economicawgs84_c7ea6fac)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_actividad_economicawgs84_c7ea6fac/metadata.json"
    title: "Metadatos de geonode:actividad_economicawgs84_c7ea6fac en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_actividad_economicawgs84_c7ea6fac/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Actividad Económica en el Municipio de La Paz"
    alt_label:
      - "geonode:actividad_economicawgs84_c7ea6fac"
      - "geodatosbolivia_planificacion_geobolivia_geonode_actividad_economicawgs84_c7ea6fac"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_actividad_economicawgs84_c7ea6fac/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12703
      sha256: "20f5e0268d7d511bf84bd4464a937aba4bcfde404474862e153ad98ae5b516a4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_actividad_economicawgs84_c7ea6fac/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47933
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_actividad_economicawgs84_c7ea6fac/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27958
      sha256: "c5d48f212901862992bc216b647fd3279c08aff90c070ae2b528a9cce18f1f8a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_actividad_economicawgs84_c7ea6fac/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_actividad_economicawgs84_c7ea6fac/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_actividad_economicawgs84_c7ea6fac/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.147746, -16.549253, -67.64, -15.549442]
---

# Actividad Económica en el Municipio de La Paz

Información geoespacial de la actividad económica a partir de un eje central y sus ramificaciones, que son elementos ordenadores del tejido urbano. En la ciudad existe una red comercial de importancia urbana conformada por mercados, ferias establecidas y de funcionamiento permanente, comercio en vía pública, tambos y comercio en edificios en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:actividad_economicawgs84_c7ea6fac`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_actividad_economicawgs84_c7ea6fac`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_actividad_economicawgs84_c7ea6fac)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 92
- **Extensión WGS84:** `[-68.147746, -16.549253, -67.64, -15.549442]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_actividad_economicawgs84_c7ea6fac/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_actividad_economicawgs84_c7ea6fac) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_actividad_economicawgs84_c7ea6fac`).
[^metadata]: Metadatos de geonode:actividad_economicawgs84_c7ea6fac en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_actividad_economicawgs84_c7ea6fac/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_actividad_economicawgs84_c7ea6fac/datapackage.json`).
