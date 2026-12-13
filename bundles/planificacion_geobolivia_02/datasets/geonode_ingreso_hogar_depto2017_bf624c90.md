---
type: "Dataset"
title: "Ingreso Per Cápita por Hogar 2017, Bolivia"
description: "Información geoespacial del ingreso promedio por cada individuo dentro de un hogar en monto de Bolivianos (Bs.). Por ejemplo, en un hogar compuesto por 5 integrantes, con un ingreso de Bs. 1000, cada individuo tiene un ingreso per cápita de Bs. 200. Fue elaborado con información del Instituto Nacio…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ingreso_hogar_depto2017_bf624c90"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ingreso_hogar_depto2017_bf624c90)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingreso_hogar_depto2017_bf624c90/metadata.json"
    title: "Metadatos de geonode:ingreso_hogar_depto2017_bf624c90 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingreso_hogar_depto2017_bf624c90/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ingreso Per Cápita por Hogar 2017, Bolivia"
    alt_label:
      - "geonode:ingreso_hogar_depto2017_bf624c90"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ingreso_hogar_depto2017_bf624c90"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ingreso_hogar_depto2017_bf624c90/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1450400
      sha256: "cb4a64652c0fd06ccbd56c8f3ed6ab2067609cdbd3b4673218681b31091bfcda"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ingreso_hogar_depto2017_bf624c90/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248608
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ingreso_hogar_depto2017_bf624c90/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 179170
      sha256: "08de45d36c5a7633da706d45e03c9fa6786415dfa5d728a3a674bb9e89b37c32"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingreso_hogar_depto2017_bf624c90/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingreso_hogar_depto2017_bf624c90/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingreso_hogar_depto2017_bf624c90/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Ingreso Per Cápita por Hogar 2017, Bolivia

Información geoespacial del ingreso promedio por cada individuo dentro de un hogar en monto de Bolivianos (Bs.). Por ejemplo, en un hogar compuesto por 5 integrantes, con un ingreso de Bs. 1000, cada individuo tiene un ingreso per cápita de Bs. 200. Fue elaborado con información del Instituto Nacional de Estadística, quien usó la Encuesta de Hogares del año 2017.

## Ficha técnica

- **Capa original:** `geonode:ingreso_hogar_depto2017_bf624c90`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ingreso_hogar_depto2017_bf624c90`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ingreso_hogar_depto2017_bf624c90)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingreso_hogar_depto2017_bf624c90/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ingreso_hogar_depto2017_bf624c90) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ingreso_hogar_depto2017_bf624c90`).
[^metadata]: Metadatos de geonode:ingreso_hogar_depto2017_bf624c90 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingreso_hogar_depto2017_bf624c90/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ingreso_hogar_depto2017_bf624c90/datapackage.json`).
