---
type: "Dataset"
title: "Mapa de áreas protegidas departamentales_ Bolivia 2012"
description: "Este mapa muestra la distribución geográfica de las áreas protegidas a nivel departamental, las cuales forman parte del Sistema Nacional de Áreas protegidas y son destinadas a la protección y mantenimiento de la Biodiversidad y de los recursos naturales y culturales asociados, declaradas bajo prote…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ap_departamentales_wgs84_2014"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ap_departamentales_wgs84_2014)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_departamentales_wgs84_2014/metadata.json"
    title: "Metadatos de geonode:ap_departamentales_wgs84_2014 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_departamentales_wgs84_2014/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de áreas protegidas departamentales_ Bolivia 2012"
    alt_label:
      - "geonode:ap_departamentales_wgs84_2014"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ap_departamentales_wgs84_2014"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ap_departamentales_wgs84_2014/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 186404
      sha256: "24ff5a93e6858a4aa827e2eb0d8970d6f7fc5e48ad95fcbe86f795a01fb3ee9c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ap_departamentales_wgs84_2014/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 415348
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ap_departamentales_wgs84_2014/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47539
      sha256: "fd0e4ec6b49ca2361aebc8616e536b44f619e68de6b2a2963536194c57a2637e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_departamentales_wgs84_2014/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_departamentales_wgs84_2014/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_departamentales_wgs84_2014/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.536636, -21.503076, -58.959633, -9.667979]
---

# Mapa de áreas protegidas departamentales_ Bolivia 2012

Este mapa muestra la distribución geográfica de las áreas protegidas a nivel departamental, las cuales forman parte del Sistema Nacional de Áreas protegidas y son destinadas a la protección y mantenimiento de la Biodiversidad y de los recursos naturales y culturales asociados, declaradas bajo protección de los Gobiernos Departamentales por norma. Elaborado por el Servicio nacional de Áreas Protegidas (SERNAP) con datos actualizados al año 2012 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:ap_departamentales_wgs84_2014`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ap_departamentales_wgs84_2014`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ap_departamentales_wgs84_2014)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-68.536636, -21.503076, -58.959633, -9.667979]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_departamentales_wgs84_2014/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ap_departamentales_wgs84_2014) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ap_departamentales_wgs84_2014`).
[^metadata]: Metadatos de geonode:ap_departamentales_wgs84_2014 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_departamentales_wgs84_2014/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_departamentales_wgs84_2014/datapackage.json`).
