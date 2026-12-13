---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Presas, Bolivia (2018)"
description: "Información geoespacial de la localización de las 56 presas en la Cuenca del Río Rocha el uso principal es para riego, la presa es una estructura que se emplaza en una corriente de agua para embalsarla y/o desviarla para su posterior aprovechamiento o para proteger una zona de sus efectos dañinos.…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_presas_b40beba9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crocha_presas_b40beba9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_presas_b40beba9/metadata.json"
    title: "Metadatos de geonode:crocha_presas_b40beba9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_presas_b40beba9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Presas, Bolivia (2018)"
    alt_label:
      - "geonode:crocha_presas_b40beba9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_crocha_presas_b40beba9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_presas_b40beba9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9290
      sha256: "4c55af47b73f5a0e2c8117cc4bb5d07456edbaa03b99b73e5bcf3cbbdc4babcb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_presas_b40beba9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28024
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_presas_b40beba9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22148
      sha256: "876295cb20e6739aa08cd428e5c5366c500ef45682fb96b50e9f7a70d8b9b8c5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_presas_b40beba9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_presas_b40beba9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_presas_b40beba9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.3972, -17.8186, -65.6114, -17.2383]
---

# Plan Director Cuenca Río Rocha - Presas, Bolivia (2018)

Información geoespacial de la localización de las 56 presas en la Cuenca del Río Rocha el uso principal es para riego, la presa es una estructura que se emplaza en una corriente de agua para embalsarla y/o desviarla para su posterior aprovechamiento o para proteger una zona de sus efectos dañinos. Dato obtenido del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016, a escala 1:250.000

## Ficha técnica

- **Capa original:** `geonode:crocha_presas_b40beba9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_crocha_presas_b40beba9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_presas_b40beba9)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 56
- **Extensión WGS84:** `[-66.3972, -17.8186, -65.6114, -17.2383]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_presas_b40beba9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crocha_presas_b40beba9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_presas_b40beba9`).
[^metadata]: Metadatos de geonode:crocha_presas_b40beba9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_presas_b40beba9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_presas_b40beba9/datapackage.json`).
