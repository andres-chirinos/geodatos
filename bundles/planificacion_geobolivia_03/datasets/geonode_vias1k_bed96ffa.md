---
type: "Dataset"
title: "Flujo vehicular diario en Bolivia (2002)"
description: "Información geoespacial del promedio de flujo vehicular diario en las principales carreteras del país, que fueron discriminados mediante el uso de distintos grosores de linea llegándose a identificar tres rangos de flujo vehicular. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias1k_bed96ffa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vias1k_bed96ffa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias1k_bed96ffa/metadata.json"
    title: "Metadatos de geonode:vias1k_bed96ffa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias1k_bed96ffa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Flujo vehicular diario en Bolivia (2002)"
    alt_label:
      - "geonode:vias1k_bed96ffa"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vias1k_bed96ffa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias1k_bed96ffa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 295338
      sha256: "b02f2a84f66d79e18809f77b63c6872744626057b3e18400890c29f2c48f7ea7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias1k_bed96ffa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 636618
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias1k_bed96ffa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 124169
      sha256: "77865af9126f14797fdcd34c2850ece30a2524703d63b84960cc9c200469c1ad"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias1k_bed96ffa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias1k_bed96ffa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias1k_bed96ffa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.513615, -22.895204, -57.71413, -10.387411]
---

# Flujo vehicular diario en Bolivia (2002)

Información geoespacial del promedio de flujo vehicular diario en las principales carreteras del país, que fueron discriminados mediante el uso de distintos grosores de linea llegándose a identificar tres rangos de flujo vehicular. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:vias1k_bed96ffa`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vias1k_bed96ffa`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias1k_bed96ffa)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 370
- **Extensión WGS84:** `[-69.513615, -22.895204, -57.71413, -10.387411]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias1k_bed96ffa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vias1k_bed96ffa) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias1k_bed96ffa`).
[^metadata]: Metadatos de geonode:vias1k_bed96ffa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias1k_bed96ffa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias1k_bed96ffa/datapackage.json`).
