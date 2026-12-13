---
type: "Dataset"
title: "Región Metropolitana del Municipio de La Paz"
description: "información geoespacial de la región metropolitana del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitanawgs84_6404b354"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitanawgs84_6404b354)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitanawgs84_6404b354/metadata.json"
    title: "Metadatos de geonode:region_metropolitanawgs84_6404b354 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitanawgs84_6404b354/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Región Metropolitana del Municipio de La Paz"
    alt_label:
      - "geonode:region_metropolitanawgs84_6404b354"
      - "geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitanawgs84_6404b354"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitanawgs84_6404b354/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 37747
      sha256: "139078fecb1c6085fa39f9850c6a5f090661becfec2624e3868780e8a5c69aaf"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitanawgs84_6404b354/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 96611
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitanawgs84_6404b354/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46639
      sha256: "0eaa75ab82f1e23df05192f093ab87632516f8158161a339c154ea04ffcdad37"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitanawgs84_6404b354/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitanawgs84_6404b354/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitanawgs84_6404b354/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.727652, -16.906708, -67.616896, -15.496617]
---

# Región Metropolitana del Municipio de La Paz

información geoespacial de la región metropolitana del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:region_metropolitanawgs84_6404b354`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitanawgs84_6404b354`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitanawgs84_6404b354)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.727652, -16.906708, -67.616896, -15.496617]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitanawgs84_6404b354/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitanawgs84_6404b354) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitanawgs84_6404b354`).
[^metadata]: Metadatos de geonode:region_metropolitanawgs84_6404b354 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitanawgs84_6404b354/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitanawgs84_6404b354/datapackage.json`).
