---
type: "Dataset"
title: "Mapa de Centros de Salud del Municipio de La Paz"
description: "El mapa presenta información espacial de la localización de establecimientos de salud denominados centros de salud en el área rural, en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centros_saludwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_centros_saludwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_saludwgs84/metadata.json"
    title: "Metadatos de geonode:centros_saludwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_saludwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Centros de Salud del Municipio de La Paz"
    alt_label:
      - "geonode:centros_saludwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_centros_saludwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centros_saludwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3576
      sha256: "18c45ca722bc399f3c5f19615700265128c7a3b18092a2487ad33a929844b901"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centros_saludwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1475
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centros_saludwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18622
      sha256: "b5a0a82a519c6700773642dc050bc98a0111fe435738ceb8f25987bb3056b063"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_saludwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_saludwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_saludwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.136051, -16.485482, -67.669254, -15.767539]
---

# Mapa de Centros de Salud del Municipio de La Paz

El mapa presenta información espacial de la localización de establecimientos de salud denominados centros de salud en el área rural, en el Municipio de La Paz.    Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:centros_saludwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_centros_saludwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centros_saludwgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.136051, -16.485482, -67.669254, -15.767539]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_saludwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_centros_saludwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centros_saludwgs84`).
[^metadata]: Metadatos de geonode:centros_saludwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_saludwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_saludwgs84/datapackage.json`).
