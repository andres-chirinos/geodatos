---
type: "Dataset"
title: "Aeropuertos de Bolivia (2008)"
description: "Información geoespacial de la distribución de los aeropuertos de Bolivia. Localizando puntos o terminales terrestres donde el transporte aéreo inicia sus funciones en territorio nacional. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aero1_0a07dcfd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aero1_0a07dcfd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aero1_0a07dcfd/metadata.json"
    title: "Metadatos de geonode:aero1_0a07dcfd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aero1_0a07dcfd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Aeropuertos de Bolivia (2008)"
    alt_label:
      - "geonode:aero1_0a07dcfd"
      - "geodatosbolivia_planificacion_geobolivia_geonode_aero1_0a07dcfd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aero1_0a07dcfd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4237
      sha256: "80918f3b8656b51b098e63ee28227e0ce974469aa0a1244d9c1be8cb3d21517a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aero1_0a07dcfd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8382
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aero1_0a07dcfd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21100
      sha256: "cc321bb484e17edb3ee6e803c93c074c99fd10a612e262c36852c8648ed30011"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aero1_0a07dcfd/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aero1_0a07dcfd/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aero1_0a07dcfd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.403313, -22.697704, -57.845006, -10.823137]
---

# Aeropuertos de Bolivia (2008)

Información geoespacial de la distribución de los aeropuertos de Bolivia. Localizando puntos o terminales terrestres donde el transporte aéreo inicia sus funciones en territorio nacional. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo

## Ficha técnica

- **Capa original:** `geonode:aero1_0a07dcfd`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_aero1_0a07dcfd`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aero1_0a07dcfd)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-69.403313, -22.697704, -57.845006, -10.823137]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aero1_0a07dcfd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aero1_0a07dcfd) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aero1_0a07dcfd`).
[^metadata]: Metadatos de geonode:aero1_0a07dcfd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aero1_0a07dcfd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aero1_0a07dcfd/datapackage.json`).
