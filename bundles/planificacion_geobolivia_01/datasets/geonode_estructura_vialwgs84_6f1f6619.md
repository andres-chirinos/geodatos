---
type: "Dataset"
title: "Estructura Vial del Municipio de La Paz (2013)"
description: "Información geoespacial de la estructura vial, jerarquizada según la conformación de la red actual en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estructura_vialwgs84_6f1f6619"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estructura_vialwgs84_6f1f6619)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estructura_vialwgs84_6f1f6619/metadata.json"
    title: "Metadatos de geonode:estructura_vialwgs84_6f1f6619 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estructura_vialwgs84_6f1f6619/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estructura Vial del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:estructura_vialwgs84_6f1f6619"
      - "geodatosbolivia_planificacion_geobolivia_geonode_estructura_vialwgs84_6f1f6619"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estructura_vialwgs84_6f1f6619/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2228583
      sha256: "7de1ff00c6c251f618bbffb1e5e4dde4a878ac7ff0256e22232b68c031b62b78"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estructura_vialwgs84_6f1f6619/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5453151
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estructura_vialwgs84_6f1f6619/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 356852
      sha256: "5f9ac193fc29df4beb130ea364f77a77ab2944cfd6b466de2c48038cfc58f229"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estructura_vialwgs84_6f1f6619/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estructura_vialwgs84_6f1f6619/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estructura_vialwgs84_6f1f6619/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.38302, -16.729175, -67.503308, -15.440567]
---

# Estructura Vial del Municipio de La Paz (2013)

Información geoespacial de la estructura vial, jerarquizada según la conformación de la red actual en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:estructura_vialwgs84_6f1f6619`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_estructura_vialwgs84_6f1f6619`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estructura_vialwgs84_6f1f6619)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1905
- **Extensión WGS84:** `[-68.38302, -16.729175, -67.503308, -15.440567]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estructura_vialwgs84_6f1f6619/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estructura_vialwgs84_6f1f6619) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estructura_vialwgs84_6f1f6619`).
[^metadata]: Metadatos de geonode:estructura_vialwgs84_6f1f6619 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estructura_vialwgs84_6f1f6619/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estructura_vialwgs84_6f1f6619/datapackage.json`).
