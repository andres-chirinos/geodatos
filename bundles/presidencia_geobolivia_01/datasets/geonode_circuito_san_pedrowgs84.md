---
type: "Dataset"
title: "Mapa del circuito San Pedro en el Municipio de La Paz, 2013"
description: "El mapa muestra información espacial del principal circuito en la zona de San Pedro en la ciudad de La Paz, en el municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuito_san_pedrowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_circuito_san_pedrowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_san_pedrowgs84/metadata.json"
    title: "Metadatos de geonode:circuito_san_pedrowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_san_pedrowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa del circuito San Pedro en el Municipio de La Paz, 2013"
    alt_label:
      - "geonode:circuito_san_pedrowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_circuito_san_pedrowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_circuito_san_pedrowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2759
      sha256: "03d6be1ea63dd8f1a7148e1a02cd6bec40ca9aaea8e9c28953f9f29632511c9f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_circuito_san_pedrowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 760
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_circuito_san_pedrowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16824
      sha256: "f2a6d4ee5c2b886be476534698823d051da328952fc276607a7e7edf8f551528"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_san_pedrowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_san_pedrowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_san_pedrowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.138336, -16.503, -68.134705, -16.497429]
---

# Mapa del circuito San Pedro en el Municipio de La Paz, 2013

El mapa muestra información espacial del principal circuito en la zona de San Pedro en la ciudad de La Paz, en el municipio de La Paz.   Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:circuito_san_pedrowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_circuito_san_pedrowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuito_san_pedrowgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.138336, -16.503, -68.134705, -16.497429]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_san_pedrowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_circuito_san_pedrowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_circuito_san_pedrowgs84`).
[^metadata]: Metadatos de geonode:circuito_san_pedrowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_san_pedrowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_circuito_san_pedrowgs84/datapackage.json`).
