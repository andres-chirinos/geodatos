---
type: "Dataset"
title: "Mapa de Densidad de Unidades Habitacional Rurales en el Municipio de La Paz"
description: "El mapa ilustra la relación de densidad que se tiene en el área rural a fin de evaluar y garantizar las condiciones adecuadas de habitabilidad, relacionadas con la dotación de servicios públicos, movilidad y espacio públic Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_densidad_ruralwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_densidad_ruralwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_ruralwgs84/metadata.json"
    title: "Metadatos de geonode:densidad_ruralwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_ruralwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Densidad de Unidades Habitacional Rurales en el Municipio de La Paz"
    alt_label:
      - "geonode:densidad_ruralwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_densidad_ruralwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_densidad_ruralwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 547346
      sha256: "4503af1147e2ac63493025cc70015c9da230f95fffba581cb49a17ee9988e228"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_densidad_ruralwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1234437
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_densidad_ruralwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 101584
      sha256: "fda355240fe190bd78ec4722c41c48cae6b6e653748f83e2e9cf3a161ff11696"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_ruralwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_ruralwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_ruralwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.164939, -16.580125, -67.384193, -15.574789]
---

# Mapa de Densidad de Unidades Habitacional Rurales en el Municipio de La Paz

El mapa ilustra la relación de densidad que se tiene en el área rural a fin de evaluar y garantizar las condiciones adecuadas de habitabilidad, relacionadas con la dotación de servicios públicos, movilidad y espacio públic Municipio de La Paz.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:densidad_ruralwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_densidad_ruralwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_densidad_ruralwgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.164939, -16.580125, -67.384193, -15.574789]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_ruralwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_densidad_ruralwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_densidad_ruralwgs84`).
[^metadata]: Metadatos de geonode:densidad_ruralwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_ruralwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_densidad_ruralwgs84/datapackage.json`).
