---
type: "Dataset"
title: "Límites municipales de Bolivia (2004)"
description: "Información geoespacial que define 327 municipios en que se divide el territorio nacional, estas unidades politico-administrativas corresponden al tercer nivel de división administrativa en Bolivia, que mediante agrupación conforman las provincias. Publicado en el año 2004 por UDAPE del Ministerio…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios2004_21d9f924"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios2004_21d9f924)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios2004_21d9f924/metadata.json"
    title: "Metadatos de geonode:municipios2004_21d9f924 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios2004_21d9f924/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límites municipales de Bolivia (2004)"
    alt_label:
      - "geonode:municipios2004_21d9f924"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios2004_21d9f924"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios2004_21d9f924/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7558612
      sha256: "87bfaf0d4c5dafe0a9d1bf6c9faff01c3ec74dc3b619d953fbd0c95e848d4046"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios2004_21d9f924/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24401371
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios2004_21d9f924/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1982239
      sha256: "0a43ebcb55feb03ce19bff9aad79533d3a03d116015d66ae0adf5eda0908aee7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios2004_21d9f924/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios2004_21d9f924/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios2004_21d9f924/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644955, -22.907245, -57.454433, -9.670213]
---

# Límites municipales de Bolivia (2004)

Información geoespacial que define 327 municipios en que se divide el territorio nacional, estas unidades politico-administrativas corresponden al tercer nivel de división administrativa en Bolivia, que mediante agrupación conforman las provincias. Publicado en el año 2004 por UDAPE del Ministerio de Planificación del Desarrollo y posteriormente por la Universidad de Texas, en base a información del periodo 2001-2004.

## Ficha técnica

- **Capa original:** `geonode:municipios2004_21d9f924`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios2004_21d9f924`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios2004_21d9f924)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 334
- **Extensión WGS84:** `[-69.644955, -22.907245, -57.454433, -9.670213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios2004_21d9f924/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios2004_21d9f924) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios2004_21d9f924`).
[^metadata]: Metadatos de geonode:municipios2004_21d9f924 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios2004_21d9f924/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios2004_21d9f924/datapackage.json`).
