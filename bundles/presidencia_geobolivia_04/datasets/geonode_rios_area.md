---
type: "Dataset"
title: "Mapa de Rios (area) de Bolivia_ 2002"
description: "Este mapa presenta la distribución y características hidrológicas de los ríos Mamore, río Madera, río Madre de Dios, río Beni, río Itenez y el río Pilcomayo que se encuentran entre los departamento de Pando, Beni, Santa Cruz y Tarija del territorio boliviano. Elaborado por la Unidad de Ordenamiento…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios_area"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rios_area)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_area/metadata.json"
    title: "Metadatos de geonode:rios_area en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_area/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Rios (area) de Bolivia_ 2002"
    alt_label:
      - "geonode:rios_area"
      - "geodatosbolivia_presidencia_geobolivia_geonode_rios_area"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rios_area/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 248850
      sha256: "5ce0e1d340f47e672ada2b10a75e582d4d233b70af6f085ec4df5f6cee56f3ff"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rios_area/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 465404
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rios_area/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 62487
      sha256: "ed90b46c63dce5cc62aac12d555c3034bc3314ce8a21196300fd123d6aa98146"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_area/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_area/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_area/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.655441, -22.260321, -60.411489, -9.654611]
---

# Mapa de Rios (area) de Bolivia_ 2002

Este mapa presenta la distribución y características hidrológicas de los ríos Mamore, río Madera, río Madre de Dios, río Beni, río Itenez y el río Pilcomayo que se encuentran entre los departamento de Pando, Beni, Santa Cruz y Tarija del territorio boliviano. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:rios_area`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_rios_area`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios_area)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.655441, -22.260321, -60.411489, -9.654611]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_area/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rios_area) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios_area`).
[^metadata]: Metadatos de geonode:rios_area en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_area/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_area/datapackage.json`).
