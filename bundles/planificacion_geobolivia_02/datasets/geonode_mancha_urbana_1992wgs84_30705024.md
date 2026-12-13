---
type: "Dataset"
title: "Mancha urbana del municipio de La Paz (1992)"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1992wgs84_30705024"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1992wgs84_30705024)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1992wgs84_30705024/metadata.json"
    title: "Metadatos de geonode:mancha_urbana_1992wgs84_30705024 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1992wgs84_30705024/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mancha urbana del municipio de La Paz (1992)"
    alt_label:
      - "geonode:mancha_urbana_1992wgs84_30705024"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1992wgs84_30705024"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1992wgs84_30705024/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 230442
      sha256: "cba7cb431251d2ac831fdc9437c251e2bfb2810238700df005fd3166a13d24e6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1992wgs84_30705024/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 466703
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1992wgs84_30705024/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 100235
      sha256: "c8b7cd78b1fbbda757ca90924f0a0e33a3719e20702c16af32be3697399fe662"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1992wgs84_30705024/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1992wgs84_30705024/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1992wgs84_30705024/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171144, -16.583427, -68.028436, -16.443936]
---

# Mancha urbana del municipio de La Paz (1992)

Información geoespacial de la mancha urbana en el Municipio de La Paz en el año 1992. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:mancha_urbana_1992wgs84_30705024`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1992wgs84_30705024`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1992wgs84_30705024)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.171144, -16.583427, -68.028436, -16.443936]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1992wgs84_30705024/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1992wgs84_30705024) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mancha_urbana_1992wgs84_30705024`).
[^metadata]: Metadatos de geonode:mancha_urbana_1992wgs84_30705024 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1992wgs84_30705024/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mancha_urbana_1992wgs84_30705024/datapackage.json`).
