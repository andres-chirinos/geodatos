---
type: "Dataset"
title: "Áreas protegidas departamentales de Bolivia (2002)"
description: "Información geoespacial de la distribución geográfica de las diferentes áreas protegidas a nivel departamental que son recursos naturales y rasgos culturales de una región determinada, delimitando áreas naturales sin o con poca intervención humana dedicadas a la protección y mantenimiento de la Bio…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aps_departamentales_21d8457c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aps_departamentales_21d8457c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_departamentales_21d8457c/metadata.json"
    title: "Metadatos de geonode:aps_departamentales_21d8457c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_departamentales_21d8457c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas protegidas departamentales de Bolivia (2002)"
    alt_label:
      - "geonode:aps_departamentales_21d8457c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_aps_departamentales_21d8457c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aps_departamentales_21d8457c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 108512
      sha256: "1a4b0a3402ffdae062d1cb60c9c34a188476af3c683624192e82a12400b400ba"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aps_departamentales_21d8457c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 256353
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aps_departamentales_21d8457c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41834
      sha256: "628ca0522087d936f8a7c58cf29b6e0fd3bc9f4bc6242f286f27b3c946b80d49"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_departamentales_21d8457c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_departamentales_21d8457c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_departamentales_21d8457c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.536636, -21.898384, -58.959633, -9.667979]
---

# Áreas protegidas departamentales de Bolivia (2002)

Información geoespacial de la distribución geográfica de las diferentes áreas protegidas a nivel departamental que son recursos naturales y rasgos culturales de una región determinada, delimitando áreas naturales sin o con poca intervención humana dedicadas a la protección y mantenimiento de la Biodiversidad y de los recursos naturales y culturales asociados, declaradas bajo protección del Estado por norma. Publicado por el Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:aps_departamentales_21d8457c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_aps_departamentales_21d8457c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aps_departamentales_21d8457c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-68.536636, -21.898384, -58.959633, -9.667979]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_departamentales_21d8457c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aps_departamentales_21d8457c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aps_departamentales_21d8457c`).
[^metadata]: Metadatos de geonode:aps_departamentales_21d8457c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_departamentales_21d8457c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aps_departamentales_21d8457c/datapackage.json`).
