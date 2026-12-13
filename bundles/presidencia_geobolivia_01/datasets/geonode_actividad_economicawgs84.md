---
type: "Dataset"
title: "Mapa de Actividad Económica en el Municipio de La Paz"
description: "El mapa presenta infromación de la actividad económica a partir de un eje central y sus ramificaciones, que son elementos ordenadores del tejido urbano. En la ciudad existe una red comercial de importancia urbana conformada por mercados, ferias establecidas y de funcionamiento permanente, comercio…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_actividad_economicawgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_actividad_economicawgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_actividad_economicawgs84/metadata.json"
    title: "Metadatos de geonode:actividad_economicawgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_actividad_economicawgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Actividad Económica en el Municipio de La Paz"
    alt_label:
      - "geonode:actividad_economicawgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_actividad_economicawgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_actividad_economicawgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12775
      sha256: "89073f6f0c931c0fb3192b351b6fe578e933d1fb2eab1843a58e7647f9500b1e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_actividad_economicawgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 46654
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_actividad_economicawgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27958
      sha256: "c5d48f212901862992bc216b647fd3279c08aff90c070ae2b528a9cce18f1f8a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_actividad_economicawgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_actividad_economicawgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_actividad_economicawgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.147746, -16.549253, -67.64, -15.549442]
---

# Mapa de Actividad Económica en el Municipio de La Paz

El mapa presenta infromación de la actividad económica a partir de un eje central y sus ramificaciones, que son elementos ordenadores del tejido urbano. En la ciudad existe una red comercial de importancia urbana conformada por mercados, ferias establecidas y de funcionamiento permanente, comercio en vía pública, tambos y comercio en edificios en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:actividad_economicawgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_actividad_economicawgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_actividad_economicawgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 92
- **Extensión WGS84:** `[-68.147746, -16.549253, -67.64, -15.549442]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_actividad_economicawgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_actividad_economicawgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_actividad_economicawgs84`).
[^metadata]: Metadatos de geonode:actividad_economicawgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_actividad_economicawgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_actividad_economicawgs84/datapackage.json`).
