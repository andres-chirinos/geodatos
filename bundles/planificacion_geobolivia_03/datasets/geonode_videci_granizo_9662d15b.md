---
type: "Dataset"
title: "RECURRENCIA HISTÓRICA DE GRANIZADAS A NIVEL COMUNIDADES 2002-2023"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_videci_granizo_9662d15b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_videci_granizo_9662d15b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_granizo_9662d15b/metadata.json"
    title: "Metadatos de geonode:videci_granizo_9662d15b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_granizo_9662d15b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "RECURRENCIA HISTÓRICA DE GRANIZADAS A NIVEL COMUNIDADES 2002-2023"
    alt_label:
      - "geonode:videci_granizo_9662d15b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_videci_granizo_9662d15b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_videci_granizo_9662d15b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 249976
      sha256: "9090f53315bfd2d702f345eb26783c9997be811698351c9ce5349c4c8db9a2da"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_videci_granizo_9662d15b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 845165
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_videci_granizo_9662d15b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 158950
      sha256: "253cf5a818588b8cf2287ca0526c12bf08b6ac2824f8ba5fa9733412af6f7c08"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_granizo_9662d15b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_granizo_9662d15b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_granizo_9662d15b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.63722, -22.88463, -57.53139, -9.645199]
---

# RECURRENCIA HISTÓRICA DE GRANIZADAS A NIVEL COMUNIDADES 2002-2023

El presente producto fue elaborado en la Infraestructura de datos espaciales del Sistema Integrado de Información y Alerta Para la Gestión del Riesgo de Desastres – SINAGERSAT. Esta cobertura muestra la recurrencia historica con datos del Observatorio Nacional de Desastres a nivel de Comunidades.

## Ficha técnica

- **Capa original:** `geonode:videci_granizo_9662d15b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_videci_granizo_9662d15b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_videci_granizo_9662d15b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 230
- **Extensión WGS84:** `[-69.63722, -22.88463, -57.53139, -9.645199]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_granizo_9662d15b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_videci_granizo_9662d15b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_videci_granizo_9662d15b`).
[^metadata]: Metadatos de geonode:videci_granizo_9662d15b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_granizo_9662d15b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_granizo_9662d15b/datapackage.json`).
