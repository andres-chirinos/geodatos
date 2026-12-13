---
type: "Dataset"
title: "Mapa de Red Geodésica del Municipio de La Paz"
description: "El mapa muestra información de la distribución y localización de la red geodésica, que es un conjunto de puntos ubicados en la superficie terrestre, en los cuales se determinan su posición geográfica (latitud, longitud y elevación) mediante el uso de receptores GPS. La creación de una red geodésica…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_geodesicawgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_geodesicawgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_geodesicawgs84/metadata.json"
    title: "Metadatos de geonode:red_geodesicawgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_geodesicawgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Red Geodésica del Municipio de La Paz"
    alt_label:
      - "geonode:red_geodesicawgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_red_geodesicawgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_geodesicawgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27645
      sha256: "2499e6f64fe3d60bca89892a0c2a722f31a3f706a7d8cc7df869d8ac2762b321"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_geodesicawgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 295143
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_geodesicawgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47156
      sha256: "0ad8b71f27f9e5d617e43b5d79126e0343ee943433b8844507892cbb9cbd0b9c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_geodesicawgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_geodesicawgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_geodesicawgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169676, -16.601713, -68.028433, -16.431973]
---

# Mapa de Red Geodésica del Municipio de La Paz

El mapa muestra información de la distribución y localización de la red geodésica, que es un conjunto de puntos ubicados en la superficie terrestre, en los cuales se determinan su posición geográfica (latitud, longitud y elevación) mediante el uso de receptores GPS. La creación de una red geodésica, tiene el objetivo de regular todos los proyectos topográficos y cartográficos, que sean realizados por dependencias estatales, municipales y empresas descentralizadas, para que los mismos queden ligados a un solo sistema de referencia geográfica. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:red_geodesicawgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_red_geodesicawgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_geodesicawgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 799
- **Extensión WGS84:** `[-68.169676, -16.601713, -68.028433, -16.431973]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_geodesicawgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_geodesicawgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_geodesicawgs84`).
[^metadata]: Metadatos de geonode:red_geodesicawgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_geodesicawgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_geodesicawgs84/datapackage.json`).
