---
type: "Dataset"
title: "Uso de Suelo Rural del Municipio de La Paz (2013)"
description: "Información geoespacial de la distribución de las unidades de uso del suelo en el área rural en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uso_de_suelo_ruralwgs84_31cdfdf8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_uso_de_suelo_ruralwgs84_31cdfdf8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_de_suelo_ruralwgs84_31cdfdf8/metadata.json"
    title: "Metadatos de geonode:uso_de_suelo_ruralwgs84_31cdfdf8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_de_suelo_ruralwgs84_31cdfdf8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Uso de Suelo Rural del Municipio de La Paz (2013)"
    alt_label:
      - "geonode:uso_de_suelo_ruralwgs84_31cdfdf8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_uso_de_suelo_ruralwgs84_31cdfdf8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uso_de_suelo_ruralwgs84_31cdfdf8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 116401
      sha256: "4f06aafb59dc22d5e9a39ed01b7aba1c8c2b2ce92c90e83fd8c616d2cc02f7b0"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uso_de_suelo_ruralwgs84_31cdfdf8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 380996
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uso_de_suelo_ruralwgs84_31cdfdf8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 93915
      sha256: "cf15bf070d5a2725903fda23a6daab126fb6b1f89069027c37141117d4d287e2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_de_suelo_ruralwgs84_31cdfdf8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_de_suelo_ruralwgs84_31cdfdf8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_de_suelo_ruralwgs84_31cdfdf8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261256, -16.542821, -67.623581, -15.496617]
---

# Uso de Suelo Rural del Municipio de La Paz (2013)

Información geoespacial de la distribución de las unidades de uso del suelo en el área rural en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:uso_de_suelo_ruralwgs84_31cdfdf8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_uso_de_suelo_ruralwgs84_31cdfdf8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uso_de_suelo_ruralwgs84_31cdfdf8)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-68.261256, -16.542821, -67.623581, -15.496617]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_de_suelo_ruralwgs84_31cdfdf8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_uso_de_suelo_ruralwgs84_31cdfdf8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uso_de_suelo_ruralwgs84_31cdfdf8`).
[^metadata]: Metadatos de geonode:uso_de_suelo_ruralwgs84_31cdfdf8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_de_suelo_ruralwgs84_31cdfdf8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uso_de_suelo_ruralwgs84_31cdfdf8/datapackage.json`).
