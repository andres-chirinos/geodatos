---
type: "Dataset"
title: "Localización de Proyectos Mi Agua IV Bolivia (2017)"
description: "Información geoespacial de la ubicación de los proyectos de agua potable y riego del Programa MIAGUA IV ejecutados a través del FPS en sus programas de inversión, datos proporcionados por el Fondo Nacional de Inversión Productiva y Social (FPS)."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_miagua_iv_9fd85561"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_miagua_iv_9fd85561)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_miagua_iv_9fd85561/metadata.json"
    title: "Metadatos de geonode:miagua_iv_9fd85561 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_miagua_iv_9fd85561/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Proyectos Mi Agua IV Bolivia (2017)"
    alt_label:
      - "geonode:miagua_iv_9fd85561"
      - "geodatosbolivia_planificacion_geobolivia_geonode_miagua_iv_9fd85561"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_miagua_iv_9fd85561/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18567
      sha256: "43761e14ade6e52f43037e43489c599856ecfd32cac506f51db9b3bc3d47e353"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_miagua_iv_9fd85561/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 66737
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_miagua_iv_9fd85561/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26935
      sha256: "2f740240d6305d29f2632d903895355b05d2371ead6af694648c7e3d76e92c47"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_miagua_iv_9fd85561/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_miagua_iv_9fd85561/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_miagua_iv_9fd85561/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.277011, -22.741675, -58.415219, -10.058056]
---

# Localización de Proyectos Mi Agua IV Bolivia (2017)

Información geoespacial de la ubicación de los proyectos de agua potable y riego del Programa MIAGUA IV ejecutados a través del FPS en sus programas de inversión, datos proporcionados por el Fondo Nacional de Inversión Productiva y Social (FPS).

## Ficha técnica

- **Capa original:** `geonode:miagua_iv_9fd85561`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_miagua_iv_9fd85561`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_miagua_iv_9fd85561)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 194
- **Extensión WGS84:** `[-69.277011, -22.741675, -58.415219, -10.058056]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_miagua_iv_9fd85561/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_miagua_iv_9fd85561) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_miagua_iv_9fd85561`).
[^metadata]: Metadatos de geonode:miagua_iv_9fd85561 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_miagua_iv_9fd85561/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_miagua_iv_9fd85561/datapackage.json`).
