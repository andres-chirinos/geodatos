---
type: "Dataset"
title: "Contaminación Atmosférica por Dioxido de Nitrógeno - Época Húmeda en el Municipio de La Paz"
description: "Los niveles de Dioxido de Nitrógeno (NO2) disminuyen en verano, especialmente en las laderas. El verano es húmedo y marcado entre Diciembre y Marzo de cada año en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La P…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_no2_humedowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_no2_humedowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_no2_humedowgs84/metadata.json"
    title: "Metadatos de geonode:no2_humedowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_no2_humedowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Contaminación Atmosférica por Dioxido de Nitrógeno - Época Húmeda en el Municipio de La Paz"
    alt_label:
      - "geonode:no2_humedowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_no2_humedowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_no2_humedowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 60601
      sha256: "5ca51426e72ccf9e32174aabaa3ef80fb39bd6b3fbeed99ba7d6ed81e7c31224"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_no2_humedowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 261552
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_no2_humedowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 107190
      sha256: "e8f6f3dd8136b6c616bf5faf70682bee4cd7f9293e39e5d4fb1035153bd8380c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_no2_humedowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_no2_humedowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_no2_humedowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17404, -16.607985, -68.01807, -16.434853]
---

# Contaminación Atmosférica por Dioxido de Nitrógeno - Época Húmeda en el Municipio de La Paz

Los niveles de Dioxido de Nitrógeno (NO2) disminuyen en verano, especialmente en las laderas. El verano es húmedo y marcado entre Diciembre y Marzo de cada año en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:no2_humedowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_no2_humedowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_no2_humedowgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 431
- **Extensión WGS84:** `[-68.17404, -16.607985, -68.01807, -16.434853]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_no2_humedowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_no2_humedowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_no2_humedowgs84`).
[^metadata]: Metadatos de geonode:no2_humedowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_no2_humedowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_no2_humedowgs84/datapackage.json`).
