---
type: "Dataset"
title: "Curvas de Nivel del Municipio de La Paz"
description: "Una curva de nivel es aquella línea que en un mapa une todos los puntos que tienen igualdad de condiciones y de altura. La información presenta datos de curvas de nivel que abarca el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_curvaswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_curvaswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvaswgs84/metadata.json"
    title: "Metadatos de geonode:curvaswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvaswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Curvas de Nivel del Municipio de La Paz"
    alt_label:
      - "geonode:curvaswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_curvaswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_curvaswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27908984
      sha256: "44f659267e1f7e66bcbd9e69626390bc84da1ffcb35d79d83f885270e26878fa"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_curvaswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 55674272
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_curvaswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5220787
      sha256: "b77900862d47e4fb489a210c682f839e2ceb6d644115415d88c4d8e1ce11ab54"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvaswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvaswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvaswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.60382, -16.895152, -67.230583, -15.378213]
---

# Curvas de Nivel del Municipio de La Paz

Una curva de nivel es aquella línea que en un mapa une todos los puntos que tienen igualdad de condiciones y de altura. La información presenta datos de curvas de nivel que abarca el Municipio de La Paz.   Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:curvaswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_curvaswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_curvaswgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3720
- **Extensión WGS84:** `[-68.60382, -16.895152, -67.230583, -15.378213]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvaswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_curvaswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_curvaswgs84`).
[^metadata]: Metadatos de geonode:curvaswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvaswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_curvaswgs84/datapackage.json`).
