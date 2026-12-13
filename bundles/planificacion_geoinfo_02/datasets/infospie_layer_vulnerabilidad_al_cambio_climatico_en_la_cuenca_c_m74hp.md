---
type: "Dataset"
title: "Vulnerabilidad al cambio climático en la Cuenca Coroico"
description: "Este mapa muestra la Vulnerabilidad al cambio climático en la Cuenca Coroico. exposición, sensibilidad y capacidad de adaptación. Se puede resumir el proceso de la siguiente manera: 1. Exposición: Identifica las áreas que estarán expuestas a los impactos del cambio climático (ej. cambios en patrone…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_d5059e8c7dc0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_d5059e8c7dc0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_en_la_cuenca_c_m74hp/metadata.json"
    title: "Metadatos de infospie:layer_vulnerabilidad_al_cambio_climatico_en_la_cuenca_c_m74hp en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_en_la_cuenca_c_m74hp/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vulnerabilidad al cambio climático en la Cuenca Coroico"
    alt_label:
      - "infospie:layer_vulnerabilidad_al_cambio_climatico_en_la_cuenca_c_m74hp"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_d5059e8c7dc0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_d5059e8c7dc0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 305401
      sha256: "62e92fdf8866f0fdcca885f4e67fa604553701b7e43a3fd723c9f023de7a3882"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_d5059e8c7dc0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1235817
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_d5059e8c7dc0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 182934
      sha256: "9f5ccabbf3f547e9f11ef937c1363d437e9573fa6e83a56293bd3bdbbe37bdbd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_en_la_cuenca_c_m74hp/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_en_la_cuenca_c_m74hp/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_en_la_cuenca_c_m74hp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538229, -16.413134, -67.227433, -15.102938]
---

# Vulnerabilidad al cambio climático en la Cuenca Coroico

Este mapa muestra la Vulnerabilidad al cambio climático en la Cuenca Coroico. exposición, sensibilidad y capacidad de adaptación. Se puede resumir el proceso de la siguiente manera:
1. Exposición: Identifica las áreas que estarán expuestas a los impactos del cambio climático (ej. cambios en patrones de lluvia, aumento de temperatura).
2. Sensibilidad: Evalúa la susceptibilidad de los ecosistemas a esos cambios.
3. Capacidad de Adaptación: Mide la habilidad de las comunidades para ajustarse a los impactos.
4. Vulnerabilidad: Combina los tres factores anteriores. Una zona es más vulnerable si está muy expuesta, sus ecosistemas son muy sensibles y su capacidad de adaptación es baja.

## Ficha técnica

- **Capa original:** `infospie:layer_vulnerabilidad_al_cambio_climatico_en_la_cuenca_c_m74hp`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_d5059e8c7dc0`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_d5059e8c7dc0)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 235
- **Extensión WGS84:** `[-68.538229, -16.413134, -67.227433, -15.102938]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_en_la_cuenca_c_m74hp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_d5059e8c7dc0) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_al_cambio_climatico_d5059e8c7dc0`).
[^metadata]: Metadatos de infospie:layer_vulnerabilidad_al_cambio_climatico_en_la_cuenca_c_m74hp en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_en_la_cuenca_c_m74hp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_al_cambio_climatico_en_la_cuenca_c_m74hp/datapackage.json`).
