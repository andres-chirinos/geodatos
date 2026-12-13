---
type: "Dataset"
title: "Trazado de la Linea Roja del Tren Metropolitano de Cochabamba"
description: "Trazado de la Linea Roja del Tren Metropolitano de Cochabamba"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_linearoja_trenmetrop_d4684973"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_linearoja_trenmetrop_d4684973)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linearoja_trenmetrop_d4684973/metadata.json"
    title: "Metadatos de geonode:linearoja_trenmetrop_d4684973 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linearoja_trenmetrop_d4684973/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Trazado de la Linea Roja del Tren Metropolitano de Cochabamba"
    alt_label:
      - "geonode:linearoja_trenmetrop_d4684973"
      - "geodatosbolivia_planificacion_geobolivia_geonode_linearoja_trenmetrop_d4684973"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_linearoja_trenmetrop_d4684973/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2394
      sha256: "084af15a794e70e4aab9ed6e7fe89660c6e103625c59eb5f33d668f8de8a52f1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_linearoja_trenmetrop_d4684973/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 657
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_linearoja_trenmetrop_d4684973/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17122
      sha256: "fc9c30daa17b89bc2231989f232f129beb6d27a92e1536585f7d08b9ea0d423d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linearoja_trenmetrop_d4684973/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linearoja_trenmetrop_d4684973/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linearoja_trenmetrop_d4684973/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.154518, -17.466386, -66.118479, -17.410605]
---

# Trazado de la Linea Roja del Tren Metropolitano de Cochabamba

Trazado de la Linea Roja del Tren Metropolitano de Cochabamba

## Ficha técnica

- **Capa original:** `geonode:linearoja_trenmetrop_d4684973`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_linearoja_trenmetrop_d4684973`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_linearoja_trenmetrop_d4684973)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.154518, -17.466386, -66.118479, -17.410605]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linearoja_trenmetrop_d4684973/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_linearoja_trenmetrop_d4684973) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_linearoja_trenmetrop_d4684973`).
[^metadata]: Metadatos de geonode:linearoja_trenmetrop_d4684973 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linearoja_trenmetrop_d4684973/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_linearoja_trenmetrop_d4684973/datapackage.json`).
