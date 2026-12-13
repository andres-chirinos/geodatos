---
type: "Dataset"
title: "Mancha Urbana del Municipio de La Paz (1956)"
description: "Información geoespacial de la mancha urbana en el Municipio de La Paz en el año 1956. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1956wgs84_26fe36ea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1956wgs84_26fe36ea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1956wgs84_26fe36ea/metadata.json"
    title: "Metadatos de geonode:mancha_urbana_1956wgs84_26fe36ea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1956wgs84_26fe36ea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mancha Urbana del Municipio de La Paz (1956)"
    alt_label:
      - "geonode:mancha_urbana_1956wgs84_26fe36ea"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1956wgs84_26fe36ea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1956wgs84_26fe36ea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23121
      sha256: "45ef5d1b088c5d6c334cca86dacd7d5ed84afc27ee5cc0737644e31e146b7edb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1956wgs84_26fe36ea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44387
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1956wgs84_26fe36ea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26018
      sha256: "53592011b5143e42f5e90ba22c7f0c5551b26b284c45b9e9bbb5eefa36adb030"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1956wgs84_26fe36ea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1956wgs84_26fe36ea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1956wgs84_26fe36ea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.164364, -16.549656, -68.077965, -16.476349]
---

# Mancha Urbana del Municipio de La Paz (1956)

Información geoespacial de la mancha urbana en el Municipio de La Paz en el año 1956. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:mancha_urbana_1956wgs84_26fe36ea`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1956wgs84_26fe36ea`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1956wgs84_26fe36ea)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.164364, -16.549656, -68.077965, -16.476349]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1956wgs84_26fe36ea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1956wgs84_26fe36ea) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1956wgs84_26fe36ea`).
[^metadata]: Metadatos de geonode:mancha_urbana_1956wgs84_26fe36ea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1956wgs84_26fe36ea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1956wgs84_26fe36ea/datapackage.json`).
