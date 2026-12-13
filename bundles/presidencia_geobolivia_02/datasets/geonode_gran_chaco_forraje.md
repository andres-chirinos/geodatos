---
type: "Dataset"
title: "Mapa de disponibilidad de forraje de la macroregión del Chaco Boliviano_ 2006"
description: "El mapa muestra la disponibilidad de forraje en la región chaqueña, determinada en función al número de meses con disponibilidad de agua en el suelo y el tipo de cobertura vegetal, estructurando las unidades de disponibilidad de forraje sobre la base de los mapas de disponibilidad de agua y vegetac…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_forraje"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_forraje)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_forraje/metadata.json"
    title: "Metadatos de geonode:gran_chaco_forraje en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_forraje/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de disponibilidad de forraje de la macroregión del Chaco Boliviano_ 2006"
    alt_label:
      - "geonode:gran_chaco_forraje"
      - "geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_forraje"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_forraje/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3440869
      sha256: "9d04fed9ea8a5933e8eed4d51652026af2f0a425487ee98725625a3732e5d81b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_forraje/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12408783
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_forraje/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1938915
      sha256: "131ba10978d1a80a50185fae73d155e6b4cc35ae1da688c3d587b16fe2798776"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_forraje/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_forraje/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_forraje/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.441418, -22.339078, -58.773683, -18.00804]
---

# Mapa de disponibilidad de forraje de la macroregión del Chaco Boliviano_ 2006

El mapa muestra la disponibilidad de forraje en la región chaqueña, determinada en función al número de meses con disponibilidad de agua en el suelo y el tipo de cobertura vegetal, estructurando las unidades de disponibilidad de forraje sobre la base de los mapas de disponibilidad de agua y vegetación. Expresada en meses, determina el número de meses al año que se cuenta con forraje necesario para la alimentación del ganado.Elaborado por el proyecto "Plan de ordenamiento territorial del chaco boliviano" (PLANCHACO) en el año 2006, producto del esfuerzo del Estado Boliviano, a través del Ministerio de Planificación del Desarrollo, mediante el Viceministerio de Planificación Territorial y Medio Ambiente en coordinación con la Mancomunidad de Municipios del Chaco Boliviano (MANCHABOL) con el apoyo financiero del PNUD.

## Ficha técnica

- **Capa original:** `geonode:gran_chaco_forraje`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_forraje`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_forraje)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3915
- **Extensión WGS84:** `[-64.441418, -22.339078, -58.773683, -18.00804]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_forraje/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_forraje) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_forraje`).
[^metadata]: Metadatos de geonode:gran_chaco_forraje en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_forraje/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_forraje/datapackage.json`).
