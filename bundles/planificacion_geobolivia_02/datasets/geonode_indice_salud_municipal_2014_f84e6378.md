---
type: "Dataset"
title: "Índice de Salud Municipal de Bolivia (2014)"
description: "Información geoespacial del Índice de Salud Municipal \"ISM\" que orienta sobre la situación global de salud en los municipios (339) de Bolivia. El mismo posibilita establecer respecto a logros relativos un conjunto de indicadores que derivan en la asignación de valores entre 0 y 1, más alto en tanto…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_indice_salud_municipal_2014_f84e6378"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_indice_salud_municipal_2014_f84e6378)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indice_salud_municipal_2014_f84e6378/metadata.json"
    title: "Metadatos de geonode:indice_salud_municipal_2014_f84e6378 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indice_salud_municipal_2014_f84e6378/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Índice de Salud Municipal de Bolivia (2014)"
    alt_label:
      - "geonode:indice_salud_municipal_2014_f84e6378"
      - "geodatosbolivia_planificacion_geobolivia_geonode_indice_salud_municipal_2014_f84e6378"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_indice_salud_municipal_2014_f84e6378/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6446533
      sha256: "703cd8382f1d0f9d8b0423c05811ec35992009a5d7d408e4cb3f0a137fb09ae5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_indice_salud_municipal_2014_f84e6378/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21913772
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_indice_salud_municipal_2014_f84e6378/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1242223
      sha256: "ab387821c84bbad064c16bcb3543ad6697a05fd2553d37fdab5baa56289a15b6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indice_salud_municipal_2014_f84e6378/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indice_salud_municipal_2014_f84e6378/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indice_salud_municipal_2014_f84e6378/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Índice de Salud Municipal de Bolivia (2014)

Información geoespacial del Índice de Salud Municipal "ISM" que orienta sobre la situación global de salud en los municipios (339) de Bolivia. El mismo posibilita establecer respecto a logros relativos un conjunto de indicadores que derivan en la asignación de valores entre 0 y 1, más alto en tanto mejor es la situación relativa de salud del municipio. La clasificación del ISM es: Muy Bajo (0,00 a 0,25), Bajo (0,25 a 0,50), Medio (0,50 a 0,75) y Alto (0,75 a 1,00), solo 21 municipios de un total de 339 tienen el ISM Alto. Elaborado por el Sistema Nacional de Información de Salud (SNIS) del Ministerio de Salud y Deportes para la gestión 2014 en base a un mismo procedimiento metodológico.

## Ficha técnica

- **Capa original:** `geonode:indice_salud_municipal_2014_f84e6378`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_indice_salud_municipal_2014_f84e6378`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_indice_salud_municipal_2014_f84e6378)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 344
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indice_salud_municipal_2014_f84e6378/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_indice_salud_municipal_2014_f84e6378) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_indice_salud_municipal_2014_f84e6378`).
[^metadata]: Metadatos de geonode:indice_salud_municipal_2014_f84e6378 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indice_salud_municipal_2014_f84e6378/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indice_salud_municipal_2014_f84e6378/datapackage.json`).
