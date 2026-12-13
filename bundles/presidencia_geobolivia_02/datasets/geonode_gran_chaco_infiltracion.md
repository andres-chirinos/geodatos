---
type: "Dataset"
title: "Mapa de perdidas por infiltracion de la macroregión del Chaco Boliviano_ 2006"
description: "El mapa muestra la relación de infiltración profunda, definida en base al análisis de recarga de aguas subterráneas, % de precipitación anual y ciclo hidrológico de la región. Identificando 3 categorías de infiltración: alta, media y baja. Elaborado por el proyecto \"Plan de ordenamiento territorial…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_infiltracion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_infiltracion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_infiltracion/metadata.json"
    title: "Metadatos de geonode:gran_chaco_infiltracion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_infiltracion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de perdidas por infiltracion de la macroregión del Chaco Boliviano_ 2006"
    alt_label:
      - "geonode:gran_chaco_infiltracion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_infiltracion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_infiltracion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 554356
      sha256: "f3c8cc2be7ffb0ae8ceaf3daaa2c9d152dbf7bf1a3bd242104ffd19c3a1526b7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_infiltracion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1561757
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_infiltracion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 169687
      sha256: "498e68cd0aad803d6d257ea78de3164e33327902e4142ae1978dde193b050889"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_infiltracion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_infiltracion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_infiltracion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.440657, -22.338124, -58.772743, -18.008287]
---

# Mapa de perdidas por infiltracion de la macroregión del Chaco Boliviano_ 2006

El mapa muestra la relación de infiltración profunda, definida en base al análisis de recarga de aguas subterráneas, % de precipitación anual y ciclo hidrológico de la región. Identificando 3 categorías de infiltración: alta, media y baja. Elaborado por el proyecto "Plan de ordenamiento territorial del chaco boliviano" (PLANCHACO) en el año 2006, producto del esfuerzo del Estado Boliviano, a través del Ministerio de Planificación del Desarrollo, mediante el Viceministerio de Planificación Territorial y Medio Ambiente en coordinación con la Mancomunidad de Municipios del Chaco Boliviano (MANCHABOL) con el apoyo financiero del PNUD.

## Ficha técnica

- **Capa original:** `geonode:gran_chaco_infiltracion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_infiltracion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_infiltracion)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 259
- **Extensión WGS84:** `[-64.440657, -22.338124, -58.772743, -18.008287]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_infiltracion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_infiltracion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_infiltracion`).
[^metadata]: Metadatos de geonode:gran_chaco_infiltracion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_infiltracion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_infiltracion/datapackage.json`).
