---
type: "Dataset"
title: "Mapa de Flujo Externo en el Municipio de La Paz"
description: "El mapa presenta información del flujo externo, que son las vias de accesibilidad como caminos entre ellas las avenidas principales en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_flujo_externowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_flujo_externowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujo_externowgs84/metadata.json"
    title: "Metadatos de geonode:flujo_externowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujo_externowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Flujo Externo en el Municipio de La Paz"
    alt_label:
      - "geonode:flujo_externowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_flujo_externowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_flujo_externowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23798
      sha256: "f5bccdadf6287751b56ed12d4acb1945d7adf533ae3ec79b493c76914eb75992"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_flujo_externowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 64073
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_flujo_externowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37347
      sha256: "29a2d2465ee8cc6813f0b718105f93464c95da0062cb68949ebb93dbaced35a6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujo_externowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujo_externowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujo_externowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.198449, -16.659846, -68.012675, -16.427828]
---

# Mapa de Flujo Externo en el Municipio de La Paz

El mapa presenta información del flujo externo, que son las vias de accesibilidad como caminos entre ellas las avenidas principales en el Municipio de La Paz.   Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:flujo_externowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_flujo_externowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_flujo_externowgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 97
- **Extensión WGS84:** `[-68.198449, -16.659846, -68.012675, -16.427828]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujo_externowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_flujo_externowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_flujo_externowgs84`).
[^metadata]: Metadatos de geonode:flujo_externowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujo_externowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujo_externowgs84/datapackage.json`).
