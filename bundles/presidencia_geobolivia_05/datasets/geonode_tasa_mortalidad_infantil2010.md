---
type: "Dataset"
title: "Tasa de Mortalidad Infantil 2005-2010_ Bolivia"
description: "Este mapa muestra el número de niños que fallecen antes de cumplir el primer año de vida, por cada 1.000 nacidos vivos durante un año determinado. Los departamentos con mayor tasa son: Oruro y Potosí. Elaborado con datos del Instituto Nacional de Estadística. Se usaron proyecciones de la Población…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasa_mortalidad_infantil2010"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tasa_mortalidad_infantil2010)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_mortalidad_infantil2010/metadata.json"
    title: "Metadatos de geonode:tasa_mortalidad_infantil2010 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_mortalidad_infantil2010/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de Mortalidad Infantil 2005-2010_ Bolivia"
    alt_label:
      - "geonode:tasa_mortalidad_infantil2010"
      - "geodatosbolivia_presidencia_geobolivia_geonode_tasa_mortalidad_infantil2010"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasa_mortalidad_infantil2010/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2012272
      sha256: "3783e0933070c9c5952b2510aaf890327dd20b09d528ae64f693884749bcf648"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasa_mortalidad_infantil2010/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248534
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_tasa_mortalidad_infantil2010/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 179787
      sha256: "47525ad65aabf9383c6ff4a3790e3173aa17ec40c21bee027a508eeb75fc0114"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_mortalidad_infantil2010/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_mortalidad_infantil2010/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_mortalidad_infantil2010/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Tasa de Mortalidad Infantil 2005-2010_ Bolivia

Este mapa muestra el número de niños que fallecen antes de cumplir el primer año de vida, por cada 1.000 nacidos vivos durante un año determinado. Los departamentos con mayor tasa son: Oruro y Potosí. Elaborado con datos del Instituto Nacional de Estadística. Se usaron proyecciones de la Población por Departamentos, según sexo y grupos de edad, 2000-2030, provistos por el INE-UNFPA-CEPAL.

## Ficha técnica

- **Capa original:** `geonode:tasa_mortalidad_infantil2010`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_tasa_mortalidad_infantil2010`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasa_mortalidad_infantil2010)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_mortalidad_infantil2010/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_tasa_mortalidad_infantil2010) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_tasa_mortalidad_infantil2010`).
[^metadata]: Metadatos de geonode:tasa_mortalidad_infantil2010 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_mortalidad_infantil2010/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_tasa_mortalidad_infantil2010/datapackage.json`).
