---
type: "Dataset"
title: "Estaciones Meteorológicas del Estado Plurinacional de Bolivia (2016)"
description: "Información geoespacial de la localización de estaciones meteorológicas en el territorio nacional actualizado por el Servicion Nacional de Metereologia e Hidrologia, estos datos se utilizan tanto para la elaboración de predicciones meteorológicas a partir de modelos numéricos como para estudios cli…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estaciones_meteorologicas_4bbbdeee"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estaciones_meteorologicas_4bbbdeee)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_meteorologicas_4bbbdeee/metadata.json"
    title: "Metadatos de geonode:estaciones_meteorologicas_4bbbdeee en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_meteorologicas_4bbbdeee/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones Meteorológicas del Estado Plurinacional de Bolivia (2016)"
    alt_label:
      - "geonode:estaciones_meteorologicas_4bbbdeee"
      - "geodatosbolivia_planificacion_geobolivia_geonode_estaciones_meteorologicas_4bbbdeee"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estaciones_meteorologicas_4bbbdeee/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24774
      sha256: "31b390e77f282852d12cf2e860eae2108e4660eeb04d462bf737856cadeeae95"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estaciones_meteorologicas_4bbbdeee/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 114328
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estaciones_meteorologicas_4bbbdeee/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40241
      sha256: "e4957f91969147f04be924f68cbacb1ca91fe7dee90e666bfcee5cf5607fbdc7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_meteorologicas_4bbbdeee/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_meteorologicas_4bbbdeee/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_meteorologicas_4bbbdeee/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.4864, -22.7708, -57.8192, -10.8164]
---

# Estaciones Meteorológicas del Estado Plurinacional de Bolivia (2016)

Información geoespacial de la localización de estaciones meteorológicas en el territorio nacional actualizado por el Servicion Nacional de Metereologia e Hidrologia, estos datos se utilizan tanto para la elaboración de predicciones meteorológicas a partir de modelos numéricos como para estudios climáticos.

## Ficha técnica

- **Capa original:** `geonode:estaciones_meteorologicas_4bbbdeee`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_estaciones_meteorologicas_4bbbdeee`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estaciones_meteorologicas_4bbbdeee)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 319
- **Extensión WGS84:** `[-69.4864, -22.7708, -57.8192, -10.8164]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_meteorologicas_4bbbdeee/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estaciones_meteorologicas_4bbbdeee) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estaciones_meteorologicas_4bbbdeee`).
[^metadata]: Metadatos de geonode:estaciones_meteorologicas_4bbbdeee en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_meteorologicas_4bbbdeee/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estaciones_meteorologicas_4bbbdeee/datapackage.json`).
