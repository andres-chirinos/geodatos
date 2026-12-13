---
type: "Dataset"
title: "Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
description: "Información geoespacial de la muestra la región metropolitana del Departamento de La Paz, que esta conformada por ocho (8) municipios: Laja, Pucarani, Viacha, Palca, Mecapaca, Achocalla, El Alto y La Paz, posee una superficie de 7.284 kilómetros cuadrados y una población total de 1.831.350 habitant…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitana_lpz_204ce34c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitana_lpz_204ce34c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitana_lpz_204ce34c/metadata.json"
    title: "Metadatos de geonode:region_metropolitana_lpz_204ce34c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitana_lpz_204ce34c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Región Metropolitana del Departamento de La Paz, Bolivia (2017)"
    alt_label:
      - "geonode:region_metropolitana_lpz_204ce34c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitana_lpz_204ce34c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitana_lpz_204ce34c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 58200
      sha256: "cd1aa9287e1fa40bc9f5bca4986f931b666826add4b493c59c440c15215973c4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitana_lpz_204ce34c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 140284
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitana_lpz_204ce34c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35940
      sha256: "7062a6b28547c95c4814605266bc8e85973bb54f684a51be8c08b50c14d09d48"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitana_lpz_204ce34c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitana_lpz_204ce34c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitana_lpz_204ce34c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.728604, -16.917103, -67.619307, -15.496734]
---

# Región Metropolitana del Departamento de La Paz, Bolivia (2017)

Información geoespacial de la muestra la región metropolitana del Departamento de La Paz, que esta conformada por ocho (8) municipios: Laja, Pucarani, Viacha, Palca, Mecapaca, Achocalla, El Alto y La Paz, posee una superficie de 7.284 kilómetros cuadrados y una población total de 1.831.350 habitantes. Actúa como un territorio con unidad histórica, geográfica, cultural y económica donde las actividades cotidianas que se producen articulan sus relaciones funcionales (empleo, producción, transporte, comunicaciones, infraestructura, servicios, educación, salud, gestión pública, etc.) construyendo una nueva realidad espacial. Elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017. Los límites de la región son de carácter netamente referencial y no son válidos para otros fines.

## Ficha técnica

- **Capa original:** `geonode:region_metropolitana_lpz_204ce34c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitana_lpz_204ce34c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitana_lpz_204ce34c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.728604, -16.917103, -67.619307, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitana_lpz_204ce34c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitana_lpz_204ce34c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_region_metropolitana_lpz_204ce34c`).
[^metadata]: Metadatos de geonode:region_metropolitana_lpz_204ce34c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitana_lpz_204ce34c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_region_metropolitana_lpz_204ce34c/datapackage.json`).
