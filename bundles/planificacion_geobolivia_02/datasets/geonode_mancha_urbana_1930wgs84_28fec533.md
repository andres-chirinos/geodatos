---
type: "Dataset"
title: "Mancha Urbana del Municipio de La Paz (1930)"
description: "Información geoespacial de la mancha urbana en el Municipio de La Paz en el año 1992. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1930wgs84_28fec533"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1930wgs84_28fec533)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1930wgs84_28fec533/metadata.json"
    title: "Metadatos de geonode:mancha_urbana_1930wgs84_28fec533 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1930wgs84_28fec533/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mancha Urbana del Municipio de La Paz (1930)"
    alt_label:
      - "geonode:mancha_urbana_1930wgs84_28fec533"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1930wgs84_28fec533"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1930wgs84_28fec533/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13912
      sha256: "dffff23f8fbfafa15a462cc451a79bd7ccf0b8e3bffa81fb17f34807b22c09ab"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1930wgs84_28fec533/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19582
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1930wgs84_28fec533/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20515
      sha256: "6a276a602d4f0bf7f52f07fe15442f05f21b4671de7c5199729aab4298db2c85"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1930wgs84_28fec533/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1930wgs84_28fec533/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1930wgs84_28fec533/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.155367, -16.529136, -68.101394, -16.485034]
---

# Mancha Urbana del Municipio de La Paz (1930)

Información geoespacial de la mancha urbana en el Municipio de La Paz en el año 1992. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:mancha_urbana_1930wgs84_28fec533`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1930wgs84_28fec533`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1930wgs84_28fec533)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.155367, -16.529136, -68.101394, -16.485034]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1930wgs84_28fec533/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1930wgs84_28fec533) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1930wgs84_28fec533`).
[^metadata]: Metadatos de geonode:mancha_urbana_1930wgs84_28fec533 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1930wgs84_28fec533/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1930wgs84_28fec533/datapackage.json`).
