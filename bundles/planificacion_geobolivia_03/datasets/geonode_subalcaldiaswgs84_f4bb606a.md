---
type: "Dataset"
title: "Subalcaldias en el Municipio de La Paz (2013)"
description: "Información geoespacial de la localización y distribución de las subalacadias en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_subalcaldiaswgs84_f4bb606a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_subalcaldiaswgs84_f4bb606a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subalcaldiaswgs84_f4bb606a/metadata.json"
    title: "Metadatos de geonode:subalcaldiaswgs84_f4bb606a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subalcaldiaswgs84_f4bb606a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Subalcaldias en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:subalcaldiaswgs84_f4bb606a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_subalcaldiaswgs84_f4bb606a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_subalcaldiaswgs84_f4bb606a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2705
      sha256: "507084d1153c53c0a280c892638728f10a08759ffd96db43f0a7af8755818ea7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_subalcaldiaswgs84_f4bb606a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2706
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_subalcaldiaswgs84_f4bb606a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18229
      sha256: "b4801532bf14e098ff89bfe464dad7965e6da84f5775f3e429cdbf148d16a926"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subalcaldiaswgs84_f4bb606a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subalcaldiaswgs84_f4bb606a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subalcaldiaswgs84_f4bb606a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.144156, -16.570562, -68.084061, -16.473034]
---

# Subalcaldias en el Municipio de La Paz (2013)

Información geoespacial de la localización y distribución de las subalacadias en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:subalcaldiaswgs84_f4bb606a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_subalcaldiaswgs84_f4bb606a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_subalcaldiaswgs84_f4bb606a)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.144156, -16.570562, -68.084061, -16.473034]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subalcaldiaswgs84_f4bb606a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_subalcaldiaswgs84_f4bb606a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_subalcaldiaswgs84_f4bb606a`).
[^metadata]: Metadatos de geonode:subalcaldiaswgs84_f4bb606a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subalcaldiaswgs84_f4bb606a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_subalcaldiaswgs84_f4bb606a/datapackage.json`).
