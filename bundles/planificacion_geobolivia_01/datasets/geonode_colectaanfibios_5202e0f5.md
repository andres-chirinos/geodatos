---
type: "Dataset"
title: "Sitios de colecta de anfibios en el departamento de Santa Cruz (2011)"
description: "Información geoespacial de la distribución espacial de la información sobre los lugares en los que se tomaron muestras de especies de anfibios (nombre científico y nombre local), donde existe una gran cantidad de especies microendémicas es decir especies que viven y están restringidas a áreas de me…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_colectaanfibios_5202e0f5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_colectaanfibios_5202e0f5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectaanfibios_5202e0f5/metadata.json"
    title: "Metadatos de geonode:colectaanfibios_5202e0f5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectaanfibios_5202e0f5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sitios de colecta de anfibios en el departamento de Santa Cruz (2011)"
    alt_label:
      - "geonode:colectaanfibios_5202e0f5"
      - "geodatosbolivia_planificacion_geobolivia_geonode_colectaanfibios_5202e0f5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_colectaanfibios_5202e0f5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42585
      sha256: "6f52712e565ffc0cca4731382346f3d35104c74f4a53a664816f7ac2fe3c01c6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_colectaanfibios_5202e0f5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 954360
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_colectaanfibios_5202e0f5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36425
      sha256: "458a9445a7bae5e24d77ac4b0b45195649e60e12b7d6c878d103eda907d835ee"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectaanfibios_5202e0f5/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectaanfibios_5202e0f5/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectaanfibios_5202e0f5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.78328, -20.06639, -57.50639, -13.55]
---

# Sitios de colecta de anfibios en el departamento de Santa Cruz (2011)

Información geoespacial de la distribución espacial de la información sobre los lugares en los que se tomaron muestras de especies de anfibios (nombre científico y nombre local), donde existe una gran cantidad de especies microendémicas es decir especies que viven y están restringidas a áreas de menor tamaño. Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el año 2011 a escala 1:100000.

## Ficha técnica

- **Capa original:** `geonode:colectaanfibios_5202e0f5`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_colectaanfibios_5202e0f5`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_colectaanfibios_5202e0f5)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1766
- **Extensión WGS84:** `[-64.78328, -20.06639, -57.50639, -13.55]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectaanfibios_5202e0f5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_colectaanfibios_5202e0f5) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_colectaanfibios_5202e0f5`).
[^metadata]: Metadatos de geonode:colectaanfibios_5202e0f5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectaanfibios_5202e0f5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectaanfibios_5202e0f5/datapackage.json`).
