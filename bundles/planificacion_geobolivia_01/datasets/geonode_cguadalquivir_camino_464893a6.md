---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Caminos, Bolivia"
description: "Información geoespacial de la georreferenciación e información relevante de las vías de acceso del Plan Director de la Cuenca del Río Guadalquivir, dato de la Administradora Boliviana de Carreteras (ABC). Información del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_camino_464893a6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_camino_464893a6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_camino_464893a6/metadata.json"
    title: "Metadatos de geonode:cguadalquivir_camino_464893a6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_camino_464893a6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir - Caminos, Bolivia"
    alt_label:
      - "geonode:cguadalquivir_camino_464893a6"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_camino_464893a6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_camino_464893a6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 154454
      sha256: "fd93e22135970e1400389a319d892d1ddeb9e89f056bfde4b3576d536dde823b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_camino_464893a6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 416612
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_camino_464893a6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48159
      sha256: "072380ffe9c1fa4119e9b479ec48ac39a70933e0315bb7706c7cb34f42bf5671"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_camino_464893a6/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_camino_464893a6/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_camino_464893a6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.007139, -21.99934, -64.424538, -21.220732]
---

# Plan Director de la Cuenca Río Guadalquivir - Caminos, Bolivia

Información geoespacial de la georreferenciación e información relevante de las vías de acceso del Plan Director de la Cuenca del Río Guadalquivir, dato de la Administradora Boliviana de Carreteras (ABC). Información del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:cguadalquivir_camino_464893a6`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_camino_464893a6`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_camino_464893a6)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 40
- **Extensión WGS84:** `[-65.007139, -21.99934, -64.424538, -21.220732]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_camino_464893a6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_camino_464893a6) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_camino_464893a6`).
[^metadata]: Metadatos de geonode:cguadalquivir_camino_464893a6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_camino_464893a6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_camino_464893a6/datapackage.json`).
