---
type: "Dataset"
title: "Mapa de Planimetria Estructurante del Municipio de La Paz"
description: "El mapa presenta información de la planimetrias estructurantes en el área urbana en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planimetrias_estructuranteswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_planimetrias_estructuranteswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetrias_estructuranteswgs84/metadata.json"
    title: "Metadatos de geonode:planimetrias_estructuranteswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetrias_estructuranteswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Planimetria Estructurante del Municipio de La Paz"
    alt_label:
      - "geonode:planimetrias_estructuranteswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_planimetrias_estructuranteswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planimetrias_estructuranteswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 175119
      sha256: "e797c0daf09784c84f31a09cd7ed7eff87645f388f6a4bde2a35988fdf0f3505"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planimetrias_estructuranteswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 453355
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_planimetrias_estructuranteswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 73680
      sha256: "20e1a6748bec05fb308878b0b42d5d7447b0494940b99c6ec6758bdc3dfb3b82"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetrias_estructuranteswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetrias_estructuranteswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetrias_estructuranteswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.168282, -16.551518, -68.026444, -16.439568]
---

# Mapa de Planimetria Estructurante del Municipio de La Paz

El mapa presenta información de la planimetrias estructurantes en el área urbana en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:planimetrias_estructuranteswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_planimetrias_estructuranteswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planimetrias_estructuranteswgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 136
- **Extensión WGS84:** `[-68.168282, -16.551518, -68.026444, -16.439568]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetrias_estructuranteswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_planimetrias_estructuranteswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_planimetrias_estructuranteswgs84`).
[^metadata]: Metadatos de geonode:planimetrias_estructuranteswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetrias_estructuranteswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_planimetrias_estructuranteswgs84/datapackage.json`).
