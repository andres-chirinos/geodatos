---
type: "Dataset"
title: "Mapa de Flujo Interno en el Municipio de La Paz"
description: "El mapa presenta información del flujo interno, que son las vías de accesibilidad como caminos entre ellas las avenidas principales en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_flujo_internowgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_flujo_internowgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujo_internowgs84/metadata.json"
    title: "Metadatos de geonode:flujo_internowgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujo_internowgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Flujo Interno en el Municipio de La Paz"
    alt_label:
      - "geonode:flujo_internowgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_flujo_internowgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_flujo_internowgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12443
      sha256: "e74fea7f2eff4fbbe0958e022a1073d571f06690d680762c5ea2846a46fb8d24"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_flujo_internowgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 30508
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_flujo_internowgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24135
      sha256: "4f9022d9ffe89ee17f405f7244556c2af1c5c82bc0a39a4b919b11fce4a89b15"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujo_internowgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujo_internowgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujo_internowgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.168643, -16.506874, -68.116793, -16.463053]
---

# Mapa de Flujo Interno en el Municipio de La Paz

El mapa presenta información del flujo interno, que son las vías de accesibilidad como caminos entre ellas las avenidas principales en el Municipio de La Paz.  Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:flujo_internowgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_flujo_internowgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_flujo_internowgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 59
- **Extensión WGS84:** `[-68.168643, -16.506874, -68.116793, -16.463053]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujo_internowgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_flujo_internowgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_flujo_internowgs84`).
[^metadata]: Metadatos de geonode:flujo_internowgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujo_internowgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_flujo_internowgs84/datapackage.json`).
