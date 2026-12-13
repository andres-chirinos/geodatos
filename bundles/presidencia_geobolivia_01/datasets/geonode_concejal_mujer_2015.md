---
type: "Dataset"
title: "Mujeres Concejalas por Departamento 2015_ Bolivia"
description: "El mapa muestra el porcentaje de mujeres que son concejalas, siete departamentos tienen alto porcentaje, en relación al año 2010, fue elaborado por el Instituto Nacional de Estadística con información del Tribunal Supremo Electoral."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_concejal_mujer_2015"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_concejal_mujer_2015)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concejal_mujer_2015/metadata.json"
    title: "Metadatos de geonode:concejal_mujer_2015 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concejal_mujer_2015/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mujeres Concejalas por Departamento 2015_ Bolivia"
    alt_label:
      - "geonode:concejal_mujer_2015"
      - "geodatosbolivia_presidencia_geobolivia_geonode_concejal_mujer_2015"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_concejal_mujer_2015/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2012278
      sha256: "702f32f13525406f90cc9055b6ccbe6f9d10c11d041bd1d8382ddd6cccc0f940"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_concejal_mujer_2015/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248475
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_concejal_mujer_2015/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 180290
      sha256: "24180e0942aaba8b2fd2bbeaf4aa0e878422a83c7b0185ad40e4456365e071b7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concejal_mujer_2015/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concejal_mujer_2015/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concejal_mujer_2015/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Mujeres Concejalas por Departamento 2015_ Bolivia

El mapa muestra el porcentaje de mujeres que son concejalas, siete departamentos tienen alto porcentaje, en relación al año 2010, fue elaborado por el Instituto Nacional de Estadística con información del Tribunal Supremo Electoral.

## Ficha técnica

- **Capa original:** `geonode:concejal_mujer_2015`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_concejal_mujer_2015`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_concejal_mujer_2015)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concejal_mujer_2015/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_concejal_mujer_2015) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_concejal_mujer_2015`).
[^metadata]: Metadatos de geonode:concejal_mujer_2015 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concejal_mujer_2015/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concejal_mujer_2015/datapackage.json`).
