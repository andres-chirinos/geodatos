---
type: "Dataset"
title: "Densidad de Población del Municipio de La Paz"
description: "Información geoespacial de la densidad de población según las Organizaciones Territoriales de Base (OTB), como unidad básica de carácter comunitario y vecinal, que ocupa un espacio territorial determinado y comprende una población sin diferenciación de grado de instrucción, ocupación, sexo o religi…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidadwgs84_c9a614a8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_densidadwgs84_c9a614a8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidadwgs84_c9a614a8/metadata.json"
    title: "Metadatos de geonode:densidadwgs84_c9a614a8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidadwgs84_c9a614a8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Densidad de Población del Municipio de La Paz"
    alt_label:
      - "geonode:densidadwgs84_c9a614a8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_densidadwgs84_c9a614a8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidadwgs84_c9a614a8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 266602
      sha256: "3535e919d124bc755e8835d8310c0cbcf0881ed96f99075815632fc74e86a0ec"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidadwgs84_c9a614a8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 905801
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_densidadwgs84_c9a614a8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 179147
      sha256: "7ce54aad274619750416b44bef12817b67940a8974c3f1e7bd7f2feb85bb5fcb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidadwgs84_c9a614a8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidadwgs84_c9a614a8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidadwgs84_c9a614a8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171689, -16.616841, -68.022516, -16.434466]
---

# Densidad de Población del Municipio de La Paz

Información geoespacial de la densidad de población según las Organizaciones Territoriales de Base (OTB), como unidad básica de carácter comunitario y vecinal, que ocupa un espacio territorial determinado y comprende una población sin diferenciación de grado de instrucción, ocupación, sexo o religión, en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:densidadwgs84_c9a614a8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_densidadwgs84_c9a614a8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidadwgs84_c9a614a8)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 496
- **Extensión WGS84:** `[-68.171689, -16.616841, -68.022516, -16.434466]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidadwgs84_c9a614a8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_densidadwgs84_c9a614a8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_densidadwgs84_c9a614a8`).
[^metadata]: Metadatos de geonode:densidadwgs84_c9a614a8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidadwgs84_c9a614a8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_densidadwgs84_c9a614a8/datapackage.json`).
