---
type: "Dataset"
title: "Mapa de Falla Normal en el Municipio de La Paz"
description: "El mapa presenta información sobre la identificación de fallas normales (Fallas por deslizamiento, la fracturas se inclina donde los bloques han cambiado de nivel sobre todo en sentido vertical. Si la masa de roca sobre una falla se mueve hacia abajo inclinada, la falla se denomina normal), en el M…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_falla_normalwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_falla_normalwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_falla_normalwgs84/metadata.json"
    title: "Metadatos de geonode:falla_normalwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_falla_normalwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Falla Normal en el Municipio de La Paz"
    alt_label:
      - "geonode:falla_normalwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_falla_normalwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_falla_normalwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15041
      sha256: "a9310ad9b65439667a46f9a5e974059b24301e72cb7cc2455a944cc8eaadbf32"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_falla_normalwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43944
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_falla_normalwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26837
      sha256: "a5db741ac913324f2643cf5b4a6b14e0042738bdfc43fda6528016f6104987a5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_falla_normalwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_falla_normalwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_falla_normalwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.174514, -16.570626, -68.024731, -16.444182]
---

# Mapa de Falla Normal en el Municipio de La Paz

El mapa presenta información sobre la identificación de fallas normales (Fallas por deslizamiento, la fracturas se inclina donde los bloques han cambiado de nivel sobre todo en sentido vertical. Si la masa de roca sobre una falla se mueve hacia abajo inclinada, la falla se denomina normal), en el Municipio de La Paz.    Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:falla_normalwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_falla_normalwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_falla_normalwgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 104
- **Extensión WGS84:** `[-68.174514, -16.570626, -68.024731, -16.444182]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_falla_normalwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_falla_normalwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_falla_normalwgs84`).
[^metadata]: Metadatos de geonode:falla_normalwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_falla_normalwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_falla_normalwgs84/datapackage.json`).
