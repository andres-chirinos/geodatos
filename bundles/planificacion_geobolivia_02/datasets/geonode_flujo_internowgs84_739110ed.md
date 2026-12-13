---
type: "Dataset"
title: "Flujo Interno en el Municipio de La Paz (2013)"
description: "Información geoespacial del flujo interno, que son las vías de accesibilidad como caminos entre ellas las avenidas principales en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_flujo_internowgs84_739110ed"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_flujo_internowgs84_739110ed)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flujo_internowgs84_739110ed/metadata.json"
    title: "Metadatos de geonode:flujo_internowgs84_739110ed en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flujo_internowgs84_739110ed/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Flujo Interno en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:flujo_internowgs84_739110ed"
      - "geodatosbolivia_planificacion_geobolivia_geonode_flujo_internowgs84_739110ed"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_flujo_internowgs84_739110ed/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10947
      sha256: "c1d6252e9458485c7d9d42dd78cd6c1ded75068e231ac2215ea3ecaa59d19aba"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_flujo_internowgs84_739110ed/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31325
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_flujo_internowgs84_739110ed/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24135
      sha256: "4f9022d9ffe89ee17f405f7244556c2af1c5c82bc0a39a4b919b11fce4a89b15"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flujo_internowgs84_739110ed/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flujo_internowgs84_739110ed/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flujo_internowgs84_739110ed/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.168643, -16.506874, -68.116793, -16.463053]
---

# Flujo Interno en el Municipio de La Paz (2013)

Información geoespacial del flujo interno, que son las vías de accesibilidad como caminos entre ellas las avenidas principales en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:flujo_internowgs84_739110ed`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_flujo_internowgs84_739110ed`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_flujo_internowgs84_739110ed)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 59
- **Extensión WGS84:** `[-68.168643, -16.506874, -68.116793, -16.463053]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flujo_internowgs84_739110ed/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_flujo_internowgs84_739110ed) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_flujo_internowgs84_739110ed`).
[^metadata]: Metadatos de geonode:flujo_internowgs84_739110ed en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flujo_internowgs84_739110ed/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_flujo_internowgs84_739110ed/datapackage.json`).
