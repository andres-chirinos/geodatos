---
type: "Dataset"
title: "Precipitación medias anuales en Bolivia (2002)"
description: "Información geoespacial de los seis (6) rangos de precipitaciones medias anuales que van desde mayor a 4000mm hasta 0 a 199mm, asignados por el estudio del Balance Hídrico y el estudio de Cuencas Hidrográficas de Bolivia. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planifi…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_precipitacion_mm_39acd854"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_precipitacion_mm_39acd854)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_precipitacion_mm_39acd854/metadata.json"
    title: "Metadatos de geonode:precipitacion_mm_39acd854 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_precipitacion_mm_39acd854/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Precipitación medias anuales en Bolivia (2002)"
    alt_label:
      - "geonode:precipitacion_mm_39acd854"
      - "geodatosbolivia_planificacion_geobolivia_geonode_precipitacion_mm_39acd854"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_precipitacion_mm_39acd854/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 205592
      sha256: "bbaa332d731a35c4a38f387d33bb3e9286f1d7aa01c3c8ffe5dbf9e8d513a19a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_precipitacion_mm_39acd854/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 461194
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_precipitacion_mm_39acd854/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 79832
      sha256: "4657dd7f167b99615c9d7db518f9fd7d4a513c01055c82b0bdccd5e7ee7c88f3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_precipitacion_mm_39acd854/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_precipitacion_mm_39acd854/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_precipitacion_mm_39acd854/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.90803, -57.452092, -9.654608]
---

# Precipitación medias anuales en Bolivia (2002)

Información geoespacial de los seis (6) rangos de precipitaciones medias anuales que van desde mayor a 4000mm hasta 0 a 199mm, asignados por el estudio del Balance Hídrico y el estudio de Cuencas Hidrográficas de Bolivia. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:precipitacion_mm_39acd854`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_precipitacion_mm_39acd854`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_precipitacion_mm_39acd854)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24
- **Extensión WGS84:** `[-69.640508, -22.90803, -57.452092, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_precipitacion_mm_39acd854/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_precipitacion_mm_39acd854) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_precipitacion_mm_39acd854`).
[^metadata]: Metadatos de geonode:precipitacion_mm_39acd854 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_precipitacion_mm_39acd854/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_precipitacion_mm_39acd854/datapackage.json`).
