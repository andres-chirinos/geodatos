---
type: "Dataset"
title: "Mapa estado de protección de la vegetación en el departamento de Santa Cruz, Bolivia 2008"
description: "Este mapa representa las áreas que indican el estado de conservación de la vegetación, representando en categorías que van desde zonas vulnerables, en peligro, en estado critico, zonas no amenazadas y extinto. Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estado_proteccion_vegetacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estado_proteccion_vegetacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_proteccion_vegetacion/metadata.json"
    title: "Metadatos de geonode:estado_proteccion_vegetacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_proteccion_vegetacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa estado de protección de la vegetación en el departamento de Santa Cruz, Bolivia 2008"
    alt_label:
      - "geonode:estado_proteccion_vegetacion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_estado_proteccion_vegetacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estado_proteccion_vegetacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15543002
      sha256: "5ec3e231edf3e978822903a6d207c5e691cd6f8a14c44bdd74b4b587d75884de"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estado_proteccion_vegetacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 39634499
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_estado_proteccion_vegetacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 9225939
      sha256: "a47b5db9b497eb2ed897e9125826abd73a0cd650dced671653a6e79d7252def5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_proteccion_vegetacion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_proteccion_vegetacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_proteccion_vegetacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.838272, -20.469907, -57.453496, -13.4728]
---

# Mapa estado de protección de la vegetación en el departamento de Santa Cruz, Bolivia 2008

Este mapa representa las áreas que indican el estado de conservación de la vegetación, representando en categorías que van desde zonas vulnerables, en peligro, en estado critico, zonas no amenazadas y extinto. Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el año 2008 a escala 1:100000.

## Ficha técnica

- **Capa original:** `geonode:estado_proteccion_vegetacion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_estado_proteccion_vegetacion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estado_proteccion_vegetacion)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12727
- **Extensión WGS84:** `[-64.838272, -20.469907, -57.453496, -13.4728]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_proteccion_vegetacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_estado_proteccion_vegetacion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_estado_proteccion_vegetacion`).
[^metadata]: Metadatos de geonode:estado_proteccion_vegetacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_proteccion_vegetacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_estado_proteccion_vegetacion/datapackage.json`).
