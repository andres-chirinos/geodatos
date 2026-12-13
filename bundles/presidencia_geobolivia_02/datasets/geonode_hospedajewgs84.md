---
type: "Dataset"
title: "Mapa de Puntos de Hospedaje en el Municipio de La Paz"
description: "El mapa presenta información espacial de localización de los puntos de hospedaje (hoteles, residenciales, alojamientos)en el área urbana de la ciudad de La Paz en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La P…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hospedajewgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hospedajewgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospedajewgs84/metadata.json"
    title: "Metadatos de geonode:hospedajewgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospedajewgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Puntos de Hospedaje en el Municipio de La Paz"
    alt_label:
      - "geonode:hospedajewgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_hospedajewgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hospedajewgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7878
      sha256: "c8a9d545bb53f59e504a2de103ea162b206d990cb105a30c64e183f8b46c119f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hospedajewgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27796
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hospedajewgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19043
      sha256: "148f11fede8542c4aa09e18d56affbb1b40d3c6d30ebda6b73f440437ac42a26"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospedajewgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospedajewgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospedajewgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.153334, -16.571465, -68.081933, -16.482164]
---

# Mapa de Puntos de Hospedaje en el Municipio de La Paz

El mapa presenta información espacial de localización de los puntos de hospedaje (hoteles, residenciales, alojamientos)en el área urbana de la ciudad de La Paz en el Municipio de La Paz.   Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:hospedajewgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_hospedajewgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hospedajewgs84)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 83
- **Extensión WGS84:** `[-68.153334, -16.571465, -68.081933, -16.482164]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospedajewgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hospedajewgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hospedajewgs84`).
[^metadata]: Metadatos de geonode:hospedajewgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospedajewgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hospedajewgs84/datapackage.json`).
