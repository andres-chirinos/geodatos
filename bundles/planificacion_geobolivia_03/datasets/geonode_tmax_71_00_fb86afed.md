---
type: "Dataset"
title: "Temperaturas máximas anuales de Bolivia - SENAMHI (2014)"
description: "Esta información presenta la distribución de temperaturas máximas medias anuales en grados centígrados, brindando un panorama del comportamiento anual de temperaturas mínimas en nuestro país. Elaborado por el Servicio Nacional de Meteorologia e Hidrología (SENAMHI) con datos actualizados a mayo de…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tmax_71_00_fb86afed"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tmax_71_00_fb86afed)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tmax_71_00_fb86afed/metadata.json"
    title: "Metadatos de geonode:tmax_71_00_fb86afed en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tmax_71_00_fb86afed/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Temperaturas máximas anuales de Bolivia - SENAMHI (2014)"
    alt_label:
      - "geonode:tmax_71_00_fb86afed"
      - "geodatosbolivia_planificacion_geobolivia_geonode_tmax_71_00_fb86afed"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tmax_71_00_fb86afed/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6335805
      sha256: "526c387e30ec675f746a6b24110d0383ced7511593152ae3801f8d817075bc68"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tmax_71_00_fb86afed/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15216836
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tmax_71_00_fb86afed/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 480897
      sha256: "515db1fd0021df40d17987f7843a4b1758bbbd817eae647e40cfa66adc76d520"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tmax_71_00_fb86afed/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tmax_71_00_fb86afed/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tmax_71_00_fb86afed/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.591975, -22.9, -57.499464, -9.69982]
---

# Temperaturas máximas anuales de Bolivia - SENAMHI (2014)

Esta información presenta la distribución de temperaturas máximas medias anuales en grados centígrados, brindando un panorama del comportamiento anual de temperaturas mínimas en nuestro país. Elaborado por el Servicio Nacional de Meteorologia e Hidrología (SENAMHI) con datos actualizados a mayo de 2014.

## Ficha técnica

- **Capa original:** `geonode:tmax_71_00_fb86afed`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_tmax_71_00_fb86afed`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tmax_71_00_fb86afed)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 69
- **Extensión WGS84:** `[-69.591975, -22.9, -57.499464, -9.69982]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tmax_71_00_fb86afed/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tmax_71_00_fb86afed) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tmax_71_00_fb86afed`).
[^metadata]: Metadatos de geonode:tmax_71_00_fb86afed en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tmax_71_00_fb86afed/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tmax_71_00_fb86afed/datapackage.json`).
