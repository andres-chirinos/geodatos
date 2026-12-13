---
type: "Dataset"
title: "Mapa de las Lineas de Transporte de Carrys del Municipio de La Paz"
description: "El Mapa muestra información de las lineas de transporte de la modalidad de transporte denominados “Carrys”, está presente en el Municipio de La Paz, Llegando a zonas centrales como así también brindando servicio a otras zonas en específico (Ej. Bolognia, Sopocachi). Elaborado por Oficialía Mayor de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_carryswgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineas_carryswgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_carryswgs84/metadata.json"
    title: "Metadatos de geonode:lineas_carryswgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_carryswgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de las Lineas de Transporte de Carrys del Municipio de La Paz"
    alt_label:
      - "geonode:lineas_carryswgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lineas_carryswgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_carryswgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 491327
      sha256: "2715a0f3651ba76778111b971b8bc19bb9abca1b45349b2682d10c71240fdab3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_carryswgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1261009
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lineas_carryswgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 204098
      sha256: "08b855c46afcbb568ec183daa47546f08d702f5383ee45dcff6478ef8a19a3cf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_carryswgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_carryswgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_carryswgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171023, -16.568479, -68.048906, -16.452314]
---

# Mapa de las Lineas de Transporte de Carrys del Municipio de La Paz

El Mapa muestra información de las lineas de transporte de la modalidad de transporte denominados “Carrys”, está presente en el Municipio de La Paz, Llegando a zonas centrales como así también brindando servicio a otras zonas en específico (Ej. Bolognia, Sopocachi). Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:lineas_carryswgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lineas_carryswgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_carryswgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 143
- **Extensión WGS84:** `[-68.171023, -16.568479, -68.048906, -16.452314]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_carryswgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lineas_carryswgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lineas_carryswgs84`).
[^metadata]: Metadatos de geonode:lineas_carryswgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_carryswgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lineas_carryswgs84/datapackage.json`).
