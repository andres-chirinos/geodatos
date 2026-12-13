---
type: "Dataset"
title: "Mapa de sitios de colecta de reptiles en el departamento de Santa Cruz, Bolivia (2011)"
description: "Este mapa representa la distribución espacial de la información sobre los lugares en los que se tomaron muestras de especies de reptiles (nombre científico y nombre local). Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el año 2011 a escala 1:100000."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_colectareptiles_04669a93"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_colectareptiles_04669a93)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectareptiles_04669a93/metadata.json"
    title: "Metadatos de geonode:colectareptiles_04669a93 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectareptiles_04669a93/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de sitios de colecta de reptiles en el departamento de Santa Cruz, Bolivia (2011)"
    alt_label:
      - "geonode:colectareptiles_04669a93"
      - "geodatosbolivia_planificacion_geobolivia_geonode_colectareptiles_04669a93"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_colectareptiles_04669a93/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 54721
      sha256: "d47ff000e01f492d172f19c895755c39109e0a800c9c23f8cf51e664896305b4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_colectareptiles_04669a93/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1181724
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_colectareptiles_04669a93/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44176
      sha256: "fabdd43f689890428b4a8d2abb2175b940019f3e396d2d6aaa1ba5f737c80957"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectareptiles_04669a93/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectareptiles_04669a93/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectareptiles_04669a93/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.78328, -20.28333, -57.50639, -13.55]
---

# Mapa de sitios de colecta de reptiles en el departamento de Santa Cruz, Bolivia (2011)

Este mapa representa la distribución espacial de la información sobre los lugares en los que se tomaron muestras de especies de reptiles (nombre científico y nombre local). Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el año 2011 a escala 1:100000.

## Ficha técnica

- **Capa original:** `geonode:colectareptiles_04669a93`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_colectareptiles_04669a93`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_colectareptiles_04669a93)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2077
- **Extensión WGS84:** `[-64.78328, -20.28333, -57.50639, -13.55]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectareptiles_04669a93/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_colectareptiles_04669a93) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_colectareptiles_04669a93`).
[^metadata]: Metadatos de geonode:colectareptiles_04669a93 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectareptiles_04669a93/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectareptiles_04669a93/datapackage.json`).
