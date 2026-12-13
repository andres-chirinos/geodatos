---
type: "Dataset"
title: "Mapa de areas con amenaza de sequia en Bolivia_ 2002"
description: "Este mapa presenta la distribución de las zonas amenazadas por sequías, identificando áreas de mayor afectación y otras de menor ocurrencia principalmente en los departamento de Potosí, Oruro, Santa Cruz, gran parte del Altiplano y Occidente, amenazas determinadas en gran medida por las característ…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sequia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sequia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sequia/metadata.json"
    title: "Metadatos de geonode:sequia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sequia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de areas con amenaza de sequia en Bolivia_ 2002"
    alt_label:
      - "geonode:sequia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_sequia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sequia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 469916
      sha256: "6b7830c423163676a2d626527b0e96d105e2d214c56f28fd6e41a730e9367cc7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sequia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1322088
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sequia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 200275
      sha256: "075be2abdbe18cdf98a03d6c6829e0ced1821e0f79c8983b3ee0927696a972db"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sequia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sequia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sequia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.659742, -22.900303, -57.486952, -9.648293]
---

# Mapa de areas con amenaza de sequia en Bolivia_ 2002

Este mapa presenta la distribución de las zonas amenazadas por sequías, identificando áreas de mayor afectación y otras de menor ocurrencia principalmente en los departamento de Potosí, Oruro, Santa Cruz, gran parte del Altiplano y Occidente, amenazas determinadas en gran medida por las características socio culturales y económicas del grupo social que inciden en la capacidad de respuesta y o prevención frente a un evento de esta naturaleza. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:sequia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_sequia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sequia)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-69.659742, -22.900303, -57.486952, -9.648293]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sequia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sequia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sequia`).
[^metadata]: Metadatos de geonode:sequia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sequia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sequia/datapackage.json`).
