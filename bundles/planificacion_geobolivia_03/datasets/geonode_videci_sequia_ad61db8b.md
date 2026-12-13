---
type: "Dataset"
title: "RECURRENCIA HISTÓRICA DE SEQUÍAS A NIVEL COMUNIDADES 2002-2023"
description: "El presente producto fue elaborado en la Infraestructura de datos espaciales del Sistema Integrado de Información y Alerta Para la Gestión del Riesgo de Desastres – SINAGERSAT. Esta cobertura muestra la recurrencia historica con datos del Observatorio Nacional de Desastres a nivel de Comunidades."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_videci_sequia_ad61db8b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_videci_sequia_ad61db8b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_sequia_ad61db8b/metadata.json"
    title: "Metadatos de geonode:videci_sequia_ad61db8b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_sequia_ad61db8b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "RECURRENCIA HISTÓRICA DE SEQUÍAS A NIVEL COMUNIDADES 2002-2023"
    alt_label:
      - "geonode:videci_sequia_ad61db8b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_videci_sequia_ad61db8b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_videci_sequia_ad61db8b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 400134
      sha256: "45572abe192b16c725efeb2271d830bcd36a4178b220c2985bc07549ee92cb5a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_videci_sequia_ad61db8b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1361132
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_videci_sequia_ad61db8b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 234954
      sha256: "40d9e193bc4343b846cb36588737007e44a6910375091fc68e7c6024a7868fa0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_sequia_ad61db8b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_sequia_ad61db8b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_sequia_ad61db8b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.63722, -22.88463, -57.53139, -9.645199]
---

# RECURRENCIA HISTÓRICA DE SEQUÍAS A NIVEL COMUNIDADES 2002-2023

El presente producto fue elaborado en la Infraestructura de datos espaciales del Sistema Integrado de Información y Alerta Para la Gestión del Riesgo de Desastres – SINAGERSAT. Esta cobertura muestra la recurrencia historica con datos del Observatorio Nacional de Desastres a nivel de Comunidades.

## Ficha técnica

- **Capa original:** `geonode:videci_sequia_ad61db8b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_videci_sequia_ad61db8b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_videci_sequia_ad61db8b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 397
- **Extensión WGS84:** `[-69.63722, -22.88463, -57.53139, -9.645199]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_sequia_ad61db8b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_videci_sequia_ad61db8b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_videci_sequia_ad61db8b`).
[^metadata]: Metadatos de geonode:videci_sequia_ad61db8b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_sequia_ad61db8b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_sequia_ad61db8b/datapackage.json`).
