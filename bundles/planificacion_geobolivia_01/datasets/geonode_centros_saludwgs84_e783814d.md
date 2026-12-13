---
type: "Dataset"
title: "Centros de Salud del Municipio de La Paz (2013)"
description: "Información geoespacial de la localización de establecimientos de salud denominados centros de salud en el área rural, en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centros_saludwgs84_e783814d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_centros_saludwgs84_e783814d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centros_saludwgs84_e783814d/metadata.json"
    title: "Metadatos de geonode:centros_saludwgs84_e783814d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centros_saludwgs84_e783814d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros de Salud del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:centros_saludwgs84_e783814d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_centros_saludwgs84_e783814d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centros_saludwgs84_e783814d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3707
      sha256: "08fa9c7211dd3ff9a41677aeb1321b95444ab48e949c787ffe3be4f8677aa77f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centros_saludwgs84_e783814d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1514
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centros_saludwgs84_e783814d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18622
      sha256: "b5a0a82a519c6700773642dc050bc98a0111fe435738ceb8f25987bb3056b063"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centros_saludwgs84_e783814d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centros_saludwgs84_e783814d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centros_saludwgs84_e783814d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.136051, -16.485482, -67.669254, -15.767539]
---

# Centros de Salud del Municipio de La Paz (2013)

Información geoespacial de la localización de establecimientos de salud denominados centros de salud en el área rural, en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:centros_saludwgs84_e783814d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_centros_saludwgs84_e783814d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centros_saludwgs84_e783814d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.136051, -16.485482, -67.669254, -15.767539]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centros_saludwgs84_e783814d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_centros_saludwgs84_e783814d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centros_saludwgs84_e783814d`).
[^metadata]: Metadatos de geonode:centros_saludwgs84_e783814d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centros_saludwgs84_e783814d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centros_saludwgs84_e783814d/datapackage.json`).
