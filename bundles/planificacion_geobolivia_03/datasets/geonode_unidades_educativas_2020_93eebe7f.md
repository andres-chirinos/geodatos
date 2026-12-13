---
type: "Dataset"
title: "Establecimientos Educativos del Estado Plurinacional de Bolivia (2020)"
description: "Información geográfica de la localización referencial de los establecimientos educativos en el territorio nacional, la información disponible es: Código, Nombre, Dirección, Zona, Distrito y Dependencia de la Unidad Educativa, también el código del Edificio Educativo, dato elaborado por el Ministeri…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_unidades_educativas_2020_93eebe7f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_unidades_educativas_2020_93eebe7f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_unidades_educativas_2020_93eebe7f/metadata.json"
    title: "Metadatos de geonode:unidades_educativas_2020_93eebe7f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_unidades_educativas_2020_93eebe7f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Establecimientos Educativos del Estado Plurinacional de Bolivia (2020)"
    alt_label:
      - "geonode:unidades_educativas_2020_93eebe7f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_unidades_educativas_2020_93eebe7f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_unidades_educativas_2020_93eebe7f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1104718
      sha256: "7d4fa1c72e2b28536affe93d77b38600e8eef487f3421019e1a4b934450b83bf"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_unidades_educativas_2020_93eebe7f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7824399
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_unidades_educativas_2020_93eebe7f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 280013
      sha256: "cf16ddaa660e3e9c3b084897e3b6aea1513fd7e0df82543ebe268a31e0dc4441"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_unidades_educativas_2020_93eebe7f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_unidades_educativas_2020_93eebe7f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_unidades_educativas_2020_93eebe7f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.564774, -22.851732, -57.705265, -10.032903]
---

# Establecimientos Educativos del Estado Plurinacional de Bolivia (2020)

Información geográfica de la localización referencial de los establecimientos educativos en el territorio nacional, la información disponible es: Código, Nombre, Dirección, Zona, Distrito y Dependencia de la Unidad Educativa, también el código del Edificio Educativo, dato elaborado por el Ministerio de Educación, Deportes y Culturas hasta mayo del 2020.

## Ficha técnica

- **Capa original:** `geonode:unidades_educativas_2020_93eebe7f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_unidades_educativas_2020_93eebe7f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_unidades_educativas_2020_93eebe7f)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17152
- **Extensión WGS84:** `[-69.564774, -22.851732, -57.705265, -10.032903]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_unidades_educativas_2020_93eebe7f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_unidades_educativas_2020_93eebe7f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_unidades_educativas_2020_93eebe7f`).
[^metadata]: Metadatos de geonode:unidades_educativas_2020_93eebe7f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_unidades_educativas_2020_93eebe7f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_unidades_educativas_2020_93eebe7f/datapackage.json`).
