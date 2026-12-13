---
type: "Dataset"
title: "Mapa de Espacio Público en el Municipio de La Paz"
description: "El mapa presenta información espacial sobre los espacios publicos (plazas, parques, etc.)en la ciudad de La Paz en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_espacio_publicowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_espacio_publicowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_espacio_publicowgs84/metadata.json"
    title: "Metadatos de geonode:espacio_publicowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_espacio_publicowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Espacio Público en el Municipio de La Paz"
    alt_label:
      - "geonode:espacio_publicowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_espacio_publicowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_espacio_publicowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 171953
      sha256: "432afd9465ba18a6c1da772e3c26872cfdd76af8ebec3e9dfde1afcb19773cb9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_espacio_publicowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 542032
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_espacio_publicowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 83933
      sha256: "5bab0f905d15b73cc5288e5f053f53628812a4c6f97d4bdc2f719f96f18417b0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_espacio_publicowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_espacio_publicowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_espacio_publicowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169746, -16.590372, -68.050955, -16.456602]
---

# Mapa de Espacio Público en el Municipio de La Paz

El mapa presenta información espacial sobre los espacios publicos (plazas, parques, etc.)en la ciudad de La Paz en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:espacio_publicowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_espacio_publicowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_espacio_publicowgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 359
- **Extensión WGS84:** `[-68.169746, -16.590372, -68.050955, -16.456602]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_espacio_publicowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_espacio_publicowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_espacio_publicowgs84`).
[^metadata]: Metadatos de geonode:espacio_publicowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_espacio_publicowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_espacio_publicowgs84/datapackage.json`).
