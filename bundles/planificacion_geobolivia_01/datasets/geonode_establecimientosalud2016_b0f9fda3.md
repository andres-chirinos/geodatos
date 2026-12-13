---
type: "Dataset"
title: "Establecimientos de Salud Bolivia (2016)"
description: "Información geoespacial de la distribución de establecimientos de salud en todo el territorio boliviano, de acuerdo al sistema de salud, la cobertura cuenta con información acerca de los diferentes tipos de establecimiento. Elaborado por el Ministerio de Salud con datos actualizados al año 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_establecimientosalud2016_b0f9fda3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_establecimientosalud2016_b0f9fda3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_establecimientosalud2016_b0f9fda3/metadata.json"
    title: "Metadatos de geonode:establecimientosalud2016_b0f9fda3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_establecimientosalud2016_b0f9fda3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Establecimientos de Salud Bolivia (2016)"
    alt_label:
      - "geonode:establecimientosalud2016_b0f9fda3"
      - "geodatosbolivia_planificacion_geobolivia_geonode_establecimientosalud2016_b0f9fda3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_establecimientosalud2016_b0f9fda3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 189110
      sha256: "8d1ddbbc2b54945736f630a8bbe6a33343b8e18baada706345b323e5c02de8e2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_establecimientosalud2016_b0f9fda3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1494248
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_establecimientosalud2016_b0f9fda3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 129564
      sha256: "1db95edc06213012189a11e12098c19982e292ea9a4073c1dda21d5ecc0847f7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_establecimientosalud2016_b0f9fda3/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_establecimientosalud2016_b0f9fda3/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_establecimientosalud2016_b0f9fda3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.569824, -22.852826, -57.71275, -10.015206]
---

# Establecimientos de Salud Bolivia (2016)

Información geoespacial de la distribución de establecimientos de salud en todo el territorio boliviano, de acuerdo al sistema de salud, la cobertura cuenta con información acerca de los diferentes tipos de establecimiento. Elaborado por el Ministerio de Salud con datos actualizados al año 2016.

## Ficha técnica

- **Capa original:** `geonode:establecimientosalud2016_b0f9fda3`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_establecimientosalud2016_b0f9fda3`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_establecimientosalud2016_b0f9fda3)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3241
- **Extensión WGS84:** `[-69.569824, -22.852826, -57.71275, -10.015206]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_establecimientosalud2016_b0f9fda3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_establecimientosalud2016_b0f9fda3) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_establecimientosalud2016_b0f9fda3`).
[^metadata]: Metadatos de geonode:establecimientosalud2016_b0f9fda3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_establecimientosalud2016_b0f9fda3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_establecimientosalud2016_b0f9fda3/datapackage.json`).
