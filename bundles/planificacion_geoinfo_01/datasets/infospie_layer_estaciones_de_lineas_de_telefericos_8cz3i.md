---
type: "Dataset"
title: "Estaciones de Líneas de Teleféricos"
description: "El mapa muestra todas las estaciones y líneas del teleférico a nivel nacional, a cargo de la empresa estatal de transporte por Cable \"Mi Teleférico\"."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_lineas_de_telefericos_8cz3i"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_lineas_de_telefericos_8cz3i)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_lineas_de_telefericos_8cz3i/metadata.json"
    title: "Metadatos de infospie:layer_estaciones_de_lineas_de_telefericos_8cz3i en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_lineas_de_telefericos_8cz3i/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones de Líneas de Teleféricos"
    alt_label:
      - "infospie:layer_estaciones_de_lineas_de_telefericos_8cz3i"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_lineas_de_telefericos_8cz3i"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_lineas_de_telefericos_8cz3i/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8842
      sha256: "9fcf90504900823500c16a04176e6b2ed23005555a0f0593cd748ed8b3976f31"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_lineas_de_telefericos_8cz3i/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23178
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_lineas_de_telefericos_8cz3i/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20297
      sha256: "7a324f1e21877949813db6235dbbb3ceaa6fd672f0866426f84d28d75bb4dcdc"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_lineas_de_telefericos_8cz3i/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_lineas_de_telefericos_8cz3i/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_lineas_de_telefericos_8cz3i/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.209791, -17.974311, -67.118155, -16.484616]
---

# Estaciones de Líneas de Teleféricos

El mapa muestra todas las estaciones y líneas del teleférico a nivel nacional, a cargo de la empresa estatal de transporte por Cable "Mi Teleférico".

## Ficha técnica

- **Capa original:** `infospie:layer_estaciones_de_lineas_de_telefericos_8cz3i`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_lineas_de_telefericos_8cz3i`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_lineas_de_telefericos_8cz3i)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 38
- **Extensión WGS84:** `[-68.209791, -17.974311, -67.118155, -16.484616]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_lineas_de_telefericos_8cz3i/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_lineas_de_telefericos_8cz3i) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_lineas_de_telefericos_8cz3i`).
[^metadata]: Metadatos de infospie:layer_estaciones_de_lineas_de_telefericos_8cz3i en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_lineas_de_telefericos_8cz3i/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_lineas_de_telefericos_8cz3i/datapackage.json`).
