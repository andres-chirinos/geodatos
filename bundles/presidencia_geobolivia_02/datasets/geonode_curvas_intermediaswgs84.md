---
type: "Dataset"
title: "Curvas de Nivel Intermedias del Municipio de La Paz"
description: "Una curva de nivel es aquella línea que en un mapa une todos los puntos que tienen igualdad de condiciones y de altura. La información presenta datos de curvas de nivel intermedias que abarca el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobier…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_curvas_intermediaswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_curvas_intermediaswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvas_intermediaswgs84/metadata.json"
    title: "Metadatos de geonode:curvas_intermediaswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvas_intermediaswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Curvas de Nivel Intermedias del Municipio de La Paz"
    alt_label:
      - "geonode:curvas_intermediaswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_curvas_intermediaswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_curvas_intermediaswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 129280505
      sha256: "8c92263c067724b317b8470fdee624d427237a8e43c5bfc0f9636c9750c8a728"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_curvas_intermediaswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 281487660
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_curvas_intermediaswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28397228
      sha256: "3e5bdd5864b550df31abe18f4fcee4c7596c5a0dfdb1e2f4887c2b7989a2ab5d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvas_intermediaswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvas_intermediaswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvas_intermediaswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.370313, -16.678188, -67.48753, -15.732756]
---

# Curvas de Nivel Intermedias del Municipio de La Paz

Una curva de nivel es aquella línea que en un mapa une todos los puntos que tienen igualdad de condiciones y de altura. La información presenta datos de curvas de nivel intermedias que abarca el Municipio de La Paz.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:curvas_intermediaswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_curvas_intermediaswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_curvas_intermediaswgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18825
- **Extensión WGS84:** `[-68.370313, -16.678188, -67.48753, -15.732756]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvas_intermediaswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_curvas_intermediaswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_curvas_intermediaswgs84`).
[^metadata]: Metadatos de geonode:curvas_intermediaswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvas_intermediaswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvas_intermediaswgs84/datapackage.json`).
