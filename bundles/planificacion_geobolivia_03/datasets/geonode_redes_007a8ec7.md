---
type: "Dataset"
title: "Redes de salud de las ciudades de La Paz y El Alto (2011)"
description: "Ubicación de las áreas de cobertura de las redes de salud en las ciudades de La Paz y El Alto, involucran a actores que brindan servicios de salud a lo largo de los distintos niveles de atención y a las personas u organizaciones que no necesariamente se desempeñan como efectores en los servicios. E…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_redes_007a8ec7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_redes_007a8ec7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redes_007a8ec7/metadata.json"
    title: "Metadatos de geonode:redes_007a8ec7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redes_007a8ec7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Redes de salud de las ciudades de La Paz y El Alto (2011)"
    alt_label:
      - "geonode:redes_007a8ec7"
      - "geodatosbolivia_planificacion_geobolivia_geonode_redes_007a8ec7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_redes_007a8ec7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16227
      sha256: "cd3210ab1b6da24d3ffc04f0f719ffad9ee1e2154a18c8bc3e80cfd4be9e4022"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_redes_007a8ec7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34820
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_redes_007a8ec7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34425
      sha256: "c7b5a182e0a50207d54a3b665dce61cfda8352e13b6a237ab5f709c590796a09"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redes_007a8ec7/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redes_007a8ec7/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redes_007a8ec7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.281345, -16.595419, -68.04125, -16.452583]
---

# Redes de salud de las ciudades de La Paz y El Alto (2011)

Ubicación de las áreas de cobertura de las redes de salud en las ciudades de La Paz y El Alto, involucran a actores que brindan servicios de salud a lo largo de los distintos niveles de atención y a las personas u organizaciones que no necesariamente se desempeñan como efectores en los servicios. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:redes_007a8ec7`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_redes_007a8ec7`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_redes_007a8ec7)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-68.281345, -16.595419, -68.04125, -16.452583]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redes_007a8ec7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_redes_007a8ec7) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_redes_007a8ec7`).
[^metadata]: Metadatos de geonode:redes_007a8ec7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redes_007a8ec7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redes_007a8ec7/datapackage.json`).
