---
type: "Dataset"
title: "Mapa de Proyectos Sudamérica (Líneas) COSIPLAN_ 2015"
description: "Lineas que representan la ubicación y extensión geográfica de Proyectos de Infraestructura de la Cartera COSIPLAN en los sectores de transporte, energía y comunicaciones. La conformación de esta Cartera fue posible a partir del desarrollo y la aplicación de la Metodología de Planificación Territori…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_linea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos_linea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_linea/metadata.json"
    title: "Metadatos de geonode:proyectos_linea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_linea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Proyectos Sudamérica (Líneas) COSIPLAN_ 2015"
    alt_label:
      - "geonode:proyectos_linea"
      - "geodatosbolivia_presidencia_geobolivia_geonode_proyectos_linea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_linea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 26217529
      sha256: "c09a256e8253fbbe35716e3617289d661bc4e9033c0d720a9532edf315fb86eb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_linea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 57284220
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_linea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1341006
      sha256: "b7b68a4bca79fc7f26f0c54781f978058fc8f81a75fa076422c123f9fe5bcfca"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_linea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_linea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_linea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-81.328231, -46.009642, -34.855381, 11.551977]
---

# Mapa de Proyectos Sudamérica (Líneas) COSIPLAN_ 2015

Lineas que representan la ubicación y extensión geográfica de Proyectos de Infraestructura de la Cartera COSIPLAN en los sectores de transporte, energía y comunicaciones. La conformación de esta Cartera fue posible a partir del desarrollo y la aplicación de la Metodología de Planificación Territorial Indicativa. Esta Metodología parte de la identificación de Ejes de Integración y Desarrollo (EIDs), los cuales organizan el territorio suramericano y ordenan la Cartera de Proyectos. La aplicación de esta metodología se llevó a cabo a través de las reuniones de los Grupos Técnicos Ejecutivos (GTEs) bajo un esquema de trabajo participativo de los doce países.

## Ficha técnica

- **Capa original:** `geonode:proyectos_linea`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_proyectos_linea`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_linea)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 386
- **Extensión WGS84:** `[-81.328231, -46.009642, -34.855381, 11.551977]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_linea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos_linea) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_linea`).
[^metadata]: Metadatos de geonode:proyectos_linea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_linea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_linea/datapackage.json`).
