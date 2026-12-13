---
type: "Dataset"
title: "Mapa del estado de conservacion de la vegetacion en el Departamento de Santa Cruz_ Bolivia 2011"
description: "Este mapa representa el estado de conservación de la vegetación en el departamento de Santa Cruz, donde se puede observar toda una gama de diferentes estados de conservación de la estructura y composición de la cobertura vegetal, incluyendo grandes áreas de bosques degradados y empobrecidos tanto e…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estado_conservacion_vegetacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estado_conservacion_vegetacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_conservacion_vegetacion/metadata.json"
    title: "Metadatos de geonode:estado_conservacion_vegetacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_conservacion_vegetacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa del estado de conservacion de la vegetacion en el Departamento de Santa Cruz_ Bolivia 2011"
    alt_label:
      - "geonode:estado_conservacion_vegetacion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_estado_conservacion_vegetacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estado_conservacion_vegetacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17679925
      sha256: "58281c1a052b2fa61c75b88771fdff636feb286a69de27fdcc55ca24bfdc3a9f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estado_conservacion_vegetacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47197815
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estado_conservacion_vegetacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 10699864
      sha256: "5b164bb12e9667ca8c3c13b351903b7515aa7dce5d9a9200cd4afaa233611834"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_conservacion_vegetacion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_conservacion_vegetacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_conservacion_vegetacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.838272, -20.469907, -57.453496, -13.4728]
---

# Mapa del estado de conservacion de la vegetacion en el Departamento de Santa Cruz_ Bolivia 2011

Este mapa representa el estado de conservación de la vegetación en el departamento de Santa Cruz, donde se puede observar toda una gama de diferentes estados de conservación de la estructura y composición de la cobertura vegetal, incluyendo grandes áreas de bosques degradados y empobrecidos tanto en sus recursos forestales como en su biodiversidad, estas alteraciones responden al impacto de perturbaciones antrópicas especificas, tales como extracción de madera y leña, propagación de quemas o incendios, ganadería extensiva, talas, caminos,etc . Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el año 2011 a escala 1:100000.

## Ficha técnica

- **Capa original:** `geonode:estado_conservacion_vegetacion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_estado_conservacion_vegetacion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estado_conservacion_vegetacion)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14514
- **Extensión WGS84:** `[-64.838272, -20.469907, -57.453496, -13.4728]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_conservacion_vegetacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estado_conservacion_vegetacion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estado_conservacion_vegetacion`).
[^metadata]: Metadatos de geonode:estado_conservacion_vegetacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_conservacion_vegetacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_conservacion_vegetacion/datapackage.json`).
