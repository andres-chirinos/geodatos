---
type: "Dataset"
title: "Estaciones de Pesaje en el Territorio Nacional"
description: "El mapa presenta la distribución de las estaciones de pesaje a nivel nacional, detallando su estado actual y las observaciones correspondientes, según la información proporcionada por la Unidad de Control de Pesos y Dimensiones de la Dirección de Operaciones de Vías Bolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_pesaje_en_el_territo_822d4ea902b2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_pesaje_en_el_territo_822d4ea902b2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_pesaje_en_el_territorio_nacional_janmt/metadata.json"
    title: "Metadatos de infospie:layer_estaciones_de_pesaje_en_el_territorio_nacional_janmt en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_pesaje_en_el_territorio_nacional_janmt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones de Pesaje en el Territorio Nacional"
    alt_label:
      - "infospie:layer_estaciones_de_pesaje_en_el_territorio_nacional_janmt"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_pesaje_en_el_territo_822d4ea902b2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_pesaje_en_el_territo_822d4ea902b2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7277
      sha256: "8517634d4a830deaad249cde9e0c17ca94e87eb8ded3a7ae27a3ca013e3d1fbe"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_pesaje_en_el_territo_822d4ea902b2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15297
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_pesaje_en_el_territo_822d4ea902b2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24213
      sha256: "d8237a27f19d820c84ca6f587e67717344f3c1611ff30b72a0781d415a7d758f"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_pesaje_en_el_territorio_nacional_janmt/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_pesaje_en_el_territorio_nacional_janmt/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_pesaje_en_el_territorio_nacional_janmt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.827362, -22.023926, -60.782673, -14.453695]
---

# Estaciones de Pesaje en el Territorio Nacional

El mapa presenta la distribución de las estaciones de pesaje a nivel nacional, detallando su estado actual y las observaciones correspondientes, según la información proporcionada por la Unidad de Control de Pesos y Dimensiones de la Dirección de Operaciones de Vías Bolivia.

## Ficha técnica

- **Capa original:** `infospie:layer_estaciones_de_pesaje_en_el_territorio_nacional_janmt`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_pesaje_en_el_territo_822d4ea902b2`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_pesaje_en_el_territo_822d4ea902b2)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 31
- **Extensión WGS84:** `[-68.827362, -22.023926, -60.782673, -14.453695]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_pesaje_en_el_territorio_nacional_janmt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_pesaje_en_el_territo_822d4ea902b2) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_pesaje_en_el_territo_822d4ea902b2`).
[^metadata]: Metadatos de infospie:layer_estaciones_de_pesaje_en_el_territorio_nacional_janmt en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_pesaje_en_el_territorio_nacional_janmt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_pesaje_en_el_territorio_nacional_janmt/datapackage.json`).
