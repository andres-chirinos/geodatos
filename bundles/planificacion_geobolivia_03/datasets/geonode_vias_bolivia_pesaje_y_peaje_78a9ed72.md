---
type: "Dataset"
title: "Estaciones de Peaje y Pesaje"
description: "Esta capa muestra la distribución espacial de las Estaciones de Pesaje y Peaje a lo Largo de la Red de carreteras del Estado."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia_pesaje_y_peaje_78a9ed72"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia_pesaje_y_peaje_78a9ed72)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia_pesaje_y_peaje_78a9ed72/metadata.json"
    title: "Metadatos de geonode:vias_bolivia_pesaje_y_peaje_78a9ed72 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia_pesaje_y_peaje_78a9ed72/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones de Peaje y Pesaje"
    alt_label:
      - "geonode:vias_bolivia_pesaje_y_peaje_78a9ed72"
      - "geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia_pesaje_y_peaje_78a9ed72"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia_pesaje_y_peaje_78a9ed72/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13651
      sha256: "a713b1741f7174a8f15005ea2d86b0175e91170e0818612a2dcbab87be4bdb07"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia_pesaje_y_peaje_78a9ed72/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 58306
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia_pesaje_y_peaje_78a9ed72/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33275
      sha256: "ab16989fae0aa2cf79913c768e927af56c55050aaa5783b7fc29fc1a119ab67a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia_pesaje_y_peaje_78a9ed72/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia_pesaje_y_peaje_78a9ed72/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia_pesaje_y_peaje_78a9ed72/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.005269, -22.726356, -57.880522, -11.014056]
---

# Estaciones de Peaje y Pesaje

Esta capa muestra la distribución espacial de las Estaciones de Pesaje y Peaje a lo Largo de la Red de carreteras del Estado.

## Ficha técnica

- **Capa original:** `geonode:vias_bolivia_pesaje_y_peaje_78a9ed72`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia_pesaje_y_peaje_78a9ed72`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia_pesaje_y_peaje_78a9ed72)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 149
- **Extensión WGS84:** `[-69.005269, -22.726356, -57.880522, -11.014056]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia_pesaje_y_peaje_78a9ed72/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia_pesaje_y_peaje_78a9ed72) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_vias_bolivia_pesaje_y_peaje_78a9ed72`).
[^metadata]: Metadatos de geonode:vias_bolivia_pesaje_y_peaje_78a9ed72 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia_pesaje_y_peaje_78a9ed72/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_vias_bolivia_pesaje_y_peaje_78a9ed72/datapackage.json`).
