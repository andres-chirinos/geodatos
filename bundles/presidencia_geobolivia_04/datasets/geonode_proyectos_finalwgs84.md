---
type: "Dataset"
title: "Mapa de Proyectos Finales en el Municipio de La Paz"
description: "El mapa presenta información de proyectos finales realizado en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_finalwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos_finalwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_finalwgs84/metadata.json"
    title: "Metadatos de geonode:proyectos_finalwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_finalwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Proyectos Finales en el Municipio de La Paz"
    alt_label:
      - "geonode:proyectos_finalwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_proyectos_finalwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_finalwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14421
      sha256: "cf302e27cd235935185ebc58fa382b453ae0af62979e7136d71977496dfdc563"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_finalwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 45620
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_finalwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21121
      sha256: "b86eb9f1ffb31d9e208f6af17ae3b4f56e942bfdb4d8d2a70e0337d74afc30dd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_finalwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_finalwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_finalwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.166176, -16.572586, -68.033814, -16.457315]
---

# Mapa de Proyectos Finales en el Municipio de La Paz

El mapa presenta información de proyectos finales realizado en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:proyectos_finalwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_proyectos_finalwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_finalwgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 115
- **Extensión WGS84:** `[-68.166176, -16.572586, -68.033814, -16.457315]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_finalwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos_finalwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_finalwgs84`).
[^metadata]: Metadatos de geonode:proyectos_finalwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_finalwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_finalwgs84/datapackage.json`).
