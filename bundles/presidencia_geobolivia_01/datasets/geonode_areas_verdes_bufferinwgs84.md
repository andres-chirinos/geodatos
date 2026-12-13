---
type: "Dataset"
title: "Mapa de Áreas Verdes (buffer) del Municipio de La Paz"
description: "El mapa presenta información de la identificación de buffers (áreas de influencia) de áreas verdes de 20, 40 y 80 metros de distancia, localizados en la Ciudad de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 20…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_verdes_bufferinwgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_verdes_bufferinwgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_verdes_bufferinwgs84/metadata.json"
    title: "Metadatos de geonode:areas_verdes_bufferinwgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_verdes_bufferinwgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Áreas Verdes (buffer) del Municipio de La Paz"
    alt_label:
      - "geonode:areas_verdes_bufferinwgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areas_verdes_bufferinwgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_verdes_bufferinwgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1368143
      sha256: "fa29dabff8b0d6d156cea627dfdefdeb89a753845eab20009d395f8a8f031c5b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_verdes_bufferinwgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3131834
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areas_verdes_bufferinwgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 237903
      sha256: "2b108a0d95118eedc29119984239dda351976154aaa52470eaa2e1f3c8ee0438"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_verdes_bufferinwgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_verdes_bufferinwgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_verdes_bufferinwgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170496, -16.591095, -68.050205, -16.455879]
---

# Mapa de Áreas Verdes (buffer) del Municipio de La Paz

El mapa presenta información de la identificación de buffers (áreas de influencia) de áreas verdes de 20, 40 y 80 metros de distancia, localizados en la Ciudad de La Paz.   Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:areas_verdes_bufferinwgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areas_verdes_bufferinwgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_verdes_bufferinwgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.170496, -16.591095, -68.050205, -16.455879]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_verdes_bufferinwgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areas_verdes_bufferinwgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areas_verdes_bufferinwgs84`).
[^metadata]: Metadatos de geonode:areas_verdes_bufferinwgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_verdes_bufferinwgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areas_verdes_bufferinwgs84/datapackage.json`).
