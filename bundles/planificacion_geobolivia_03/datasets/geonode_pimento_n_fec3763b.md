---
type: "Dataset"
title: "Producción de Pimentón en el Departamento de La Paz"
description: "Las áreas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. Existen dos áreas con potencial de producción de este cultivo, pero ambas se encuentran dentro la zona de los Valles Cerrados. Una de las áreas dentro esta zona se ubica al nor-oeste y la otr…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pimento_n_fec3763b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pimento_n_fec3763b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pimento_n_fec3763b/metadata.json"
    title: "Metadatos de geonode:pimento_n_fec3763b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pimento_n_fec3763b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de Pimentón en el Departamento de La Paz"
    alt_label:
      - "geonode:pimento_n_fec3763b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_pimento_n_fec3763b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pimento_n_fec3763b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 628640
      sha256: "ab767d37f397b22d257059fc75567544601b2c9670bf3992896e59b7092bc68e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pimento_n_fec3763b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1537229
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pimento_n_fec3763b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 114017
      sha256: "f94e650aafcc4b12268bb8387a80294009cba8591de5e03849678a446f5b675b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pimento_n_fec3763b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pimento_n_fec3763b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pimento_n_fec3763b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.211963, -17.618295, -66.732113, -11.849681]
---

# Producción de Pimentón en el Departamento de La Paz

Las áreas de producción de este cultivo se extienden por las 5 zonas agroproductivas del Departamento. Existen dos áreas con potencial de producción de este cultivo, pero ambas se encuentran dentro la zona de los Valles Cerrados. Una de las áreas dentro esta zona se ubica al nor-oeste y la otra se ubica al sur-este. La mayor producción de este cultivo está distribuida en cuatro municipios (Sorata, Tacacoma, Cairoma y Chuma) que llegan a sumar el 81% de la producción a nivel departamental.

## Ficha técnica

- **Capa original:** `geonode:pimento_n_fec3763b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_pimento_n_fec3763b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pimento_n_fec3763b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-69.211963, -17.618295, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pimento_n_fec3763b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pimento_n_fec3763b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pimento_n_fec3763b`).
[^metadata]: Metadatos de geonode:pimento_n_fec3763b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pimento_n_fec3763b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pimento_n_fec3763b/datapackage.json`).
