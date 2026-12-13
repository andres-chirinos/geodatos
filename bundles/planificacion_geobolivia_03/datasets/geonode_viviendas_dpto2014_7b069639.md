---
type: "Dataset"
title: "Viviendas Concluidas por Departamento gestión 2014, Bolivia"
description: "Información geográfica que identifica un total de 12.262 viviendas concluidas por departamento en la gestión 2014 en el territorio nacional, el departamento de La Paz tiene mayor número de viviendas construidas, este proyecto mejora la calidad de vida de la población boliviana. Fuente Agencia Estat…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2014_7b069639"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2014_7b069639)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2014_7b069639/metadata.json"
    title: "Metadatos de geonode:viviendas_dpto2014_7b069639 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2014_7b069639/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Viviendas Concluidas por Departamento gestión 2014, Bolivia"
    alt_label:
      - "geonode:viviendas_dpto2014_7b069639"
      - "geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2014_7b069639"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2014_7b069639/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2836937
      sha256: "01eefe7908e00976ccf5af8e7d8250972dbdd9fee46d7c11f7ec1530a69f2457"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2014_7b069639/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9084371
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2014_7b069639/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 439501
      sha256: "5ad8f1369dc9ead0ba06419bc4bd3047656951498a99af35c67f8bb6f91d3088"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2014_7b069639/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2014_7b069639/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2014_7b069639/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Viviendas Concluidas por Departamento gestión 2014, Bolivia

Información geográfica que identifica un total de 12.262 viviendas concluidas por departamento en la gestión 2014 en el territorio nacional, el departamento de La Paz tiene mayor número de viviendas construidas, este proyecto mejora la calidad de vida de la población boliviana. Fuente Agencia Estatal de Vivienda.

## Ficha técnica

- **Capa original:** `geonode:viviendas_dpto2014_7b069639`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2014_7b069639`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2014_7b069639)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2014_7b069639/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2014_7b069639) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_viviendas_dpto2014_7b069639`).
[^metadata]: Metadatos de geonode:viviendas_dpto2014_7b069639 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2014_7b069639/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_viviendas_dpto2014_7b069639/datapackage.json`).
