---
type: "Dataset"
title: "Ingreso Per Cápita por Hogar 2017_ Bolivia"
description: "Este mapa muestra el ingreso promedio por cada individuo dentro de un hogar en monto de Bolivianos (Bs.). Por ejemplo, en un hogar compuesto por 5 integrantes, con un ingreso de Bs. 1000, cada individuo tiene un ingreso per cápita de Bs. 200. Fue elaborado con información del Instituto Nacional de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingreso_hogar_depto2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ingreso_hogar_depto2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingreso_hogar_depto2017/metadata.json"
    title: "Metadatos de geonode:ingreso_hogar_depto2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingreso_hogar_depto2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ingreso Per Cápita por Hogar 2017_ Bolivia"
    alt_label:
      - "geonode:ingreso_hogar_depto2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ingreso_hogar_depto2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingreso_hogar_depto2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2012239
      sha256: "bd0d44be5109db5d83b75df4dfdb36ab9bba3822b383a405b7ad974a21508ec8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingreso_hogar_depto2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248491
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingreso_hogar_depto2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 179170
      sha256: "08de45d36c5a7633da706d45e03c9fa6786415dfa5d728a3a674bb9e89b37c32"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingreso_hogar_depto2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingreso_hogar_depto2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingreso_hogar_depto2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Ingreso Per Cápita por Hogar 2017_ Bolivia

Este mapa muestra el ingreso promedio por cada individuo dentro de un hogar en monto de Bolivianos (Bs.). Por ejemplo, en un hogar compuesto por 5 integrantes, con un ingreso de Bs. 1000, cada individuo tiene un ingreso per cápita de Bs. 200. Fue elaborado con información del Instituto Nacional de Estadística, quien usó la Encuesta de Hogares del año 2017.

## Ficha técnica

- **Capa original:** `geonode:ingreso_hogar_depto2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ingreso_hogar_depto2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingreso_hogar_depto2017)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingreso_hogar_depto2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ingreso_hogar_depto2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingreso_hogar_depto2017`).
[^metadata]: Metadatos de geonode:ingreso_hogar_depto2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingreso_hogar_depto2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingreso_hogar_depto2017/datapackage.json`).
