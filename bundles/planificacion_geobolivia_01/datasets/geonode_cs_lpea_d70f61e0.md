---
type: "Dataset"
title: "Centros de salud de las ciudades de La Paz y El Alto (2011)"
description: "Información geoespacial de la distribución de los establecimientos de salud en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cs_lpea_d70f61e0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cs_lpea_d70f61e0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cs_lpea_d70f61e0/metadata.json"
    title: "Metadatos de geonode:cs_lpea_d70f61e0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cs_lpea_d70f61e0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros de salud de las ciudades de La Paz y El Alto (2011)"
    alt_label:
      - "geonode:cs_lpea_d70f61e0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cs_lpea_d70f61e0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cs_lpea_d70f61e0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17060
      sha256: "ed90da66404fc2ee2afdea23204f0b2c6b0da638d6ffa58418e971c9908e2a6d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cs_lpea_d70f61e0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 78490
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cs_lpea_d70f61e0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28782
      sha256: "5cd2fc8970914af333c815134a37b8560b4bd016ece4335cfc4ef4318865b448"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cs_lpea_d70f61e0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cs_lpea_d70f61e0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cs_lpea_d70f61e0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.277496, -16.590838, -68.045816, -16.457357]
---

# Centros de salud de las ciudades de La Paz y El Alto (2011)

Información geoespacial de la distribución de los establecimientos de salud en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:cs_lpea_d70f61e0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cs_lpea_d70f61e0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cs_lpea_d70f61e0)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 269
- **Extensión WGS84:** `[-68.277496, -16.590838, -68.045816, -16.457357]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cs_lpea_d70f61e0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cs_lpea_d70f61e0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cs_lpea_d70f61e0`).
[^metadata]: Metadatos de geonode:cs_lpea_d70f61e0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cs_lpea_d70f61e0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cs_lpea_d70f61e0/datapackage.json`).
