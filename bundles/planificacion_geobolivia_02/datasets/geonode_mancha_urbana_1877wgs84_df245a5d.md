---
type: "Dataset"
title: "Mancha Urbana del Municipio de La Paz (1877)"
description: "Información geoespacial de la mancha urbana en el Municipio de La Paz en el año 1877. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1877wgs84_df245a5d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1877wgs84_df245a5d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1877wgs84_df245a5d/metadata.json"
    title: "Metadatos de geonode:mancha_urbana_1877wgs84_df245a5d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1877wgs84_df245a5d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mancha Urbana del Municipio de La Paz (1877)"
    alt_label:
      - "geonode:mancha_urbana_1877wgs84_df245a5d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1877wgs84_df245a5d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1877wgs84_df245a5d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8888
      sha256: "5b4ab14f0d2040c65cba641970927ebe1ae9e2f0e05e4e07867bbe1e05f217f3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1877wgs84_df245a5d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5694
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1877wgs84_df245a5d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17727
      sha256: "02c078fb5f30ef74af585d38168da299a8ae994b0ca6d8fde6a47708752d3633"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1877wgs84_df245a5d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1877wgs84_df245a5d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1877wgs84_df245a5d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.145967, -16.504394, -68.128112, -16.489318]
---

# Mancha Urbana del Municipio de La Paz (1877)

Información geoespacial de la mancha urbana en el Municipio de La Paz en el año 1877. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:mancha_urbana_1877wgs84_df245a5d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1877wgs84_df245a5d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1877wgs84_df245a5d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.145967, -16.504394, -68.128112, -16.489318]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1877wgs84_df245a5d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1877wgs84_df245a5d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1877wgs84_df245a5d`).
[^metadata]: Metadatos de geonode:mancha_urbana_1877wgs84_df245a5d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1877wgs84_df245a5d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1877wgs84_df245a5d/datapackage.json`).
