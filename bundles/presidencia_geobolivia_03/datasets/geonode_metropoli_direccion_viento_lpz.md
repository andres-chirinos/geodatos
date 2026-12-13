---
type: "Dataset"
title: "Mapa Dirección y Velocidad Media del Viento de la Región Metropolitana del Departamento de La Paz, Bolivia 2017"
description: "Al presentar una topografía variada se produce un desigual calentamiento de la superficie terrestre y de la atmósfera por lo tanto las masas de aire de mayor temperatura tienden a ascender y su lugar es ocupada por las masas de aire circundante más frío. En la Región Metropolitana del Departamento…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_direccion_viento_lpz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_direccion_viento_lpz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_direccion_viento_lpz/metadata.json"
    title: "Metadatos de geonode:metropoli_direccion_viento_lpz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_direccion_viento_lpz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Dirección y Velocidad Media del Viento de la Región Metropolitana del Departamento de La Paz, Bolivia 2017"
    alt_label:
      - "geonode:metropoli_direccion_viento_lpz"
      - "geodatosbolivia_presidencia_geobolivia_geonode_metropoli_direccion_viento_lpz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_direccion_viento_lpz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7019
      sha256: "b330909ae1858d502e03a99ef7d219c39d06a8a93ce8b0ae9cdce3174aa34230"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_direccion_viento_lpz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22233
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_direccion_viento_lpz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26488
      sha256: "b830567b7fa774661c393e77ae1f8e7d19a9b459a13ccc09b921ef0520860378"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_direccion_viento_lpz/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_direccion_viento_lpz/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_direccion_viento_lpz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.630457, -16.854266, -67.690963, -15.496181]
---

# Mapa Dirección y Velocidad Media del Viento de la Región Metropolitana del Departamento de La Paz, Bolivia 2017

Al presentar una topografía variada se produce un desigual calentamiento de la superficie terrestre y de la atmósfera por lo tanto las masas de aire de mayor temperatura tienden a ascender y su lugar es ocupada por las masas de aire circundante más frío. En la Región Metropolitana del Departamento de La Paz se presenta una velocidad máxima del viento de 15,6 Km/h y una mínima de 3.3 Km/h. Elaborado por la Secretaria Municipal de Planificación para el Desarrollo del Gobierno Autónomo Municipal de La Paz y el Instituto de Investigaciones Geográficas, Carrera de Ingeniería Geográfica - UMSA y presentado en el mes de agosto del 2017. Los límites de la región son de carácter netamente referencial y no son válidos para otros fines.

## Ficha técnica

- **Capa original:** `geonode:metropoli_direccion_viento_lpz`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_metropoli_direccion_viento_lpz`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_direccion_viento_lpz)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 85
- **Extensión WGS84:** `[-68.630457, -16.854266, -67.690963, -15.496181]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_direccion_viento_lpz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_metropoli_direccion_viento_lpz) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_metropoli_direccion_viento_lpz`).
[^metadata]: Metadatos de geonode:metropoli_direccion_viento_lpz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_direccion_viento_lpz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_metropoli_direccion_viento_lpz/datapackage.json`).
