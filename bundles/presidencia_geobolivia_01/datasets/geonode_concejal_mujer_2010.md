---
type: "Dataset"
title: "Mujeres Concejalas por Departamento 2010, Bolivia"
description: "El mapa muestra el porcentaje de mujeres que son Concejalas en la participación política, solo el departamento de Pando tiene mayor porcentaje en relación a los 8 departamentos, fue elaborado por el Instituto Nacional de Estadística con información del Tribunal Supremo Electoral."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_concejal_mujer_2010"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_concejal_mujer_2010)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concejal_mujer_2010/metadata.json"
    title: "Metadatos de geonode:concejal_mujer_2010 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concejal_mujer_2010/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mujeres Concejalas por Departamento 2010, Bolivia"
    alt_label:
      - "geonode:concejal_mujer_2010"
      - "geodatosbolivia_presidencia_geobolivia_geonode_concejal_mujer_2010"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_concejal_mujer_2010/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2012276
      sha256: "c4e39015457714d6293ededb418ff1502783ce30f0cfc6080a1002a678e92d1f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_concejal_mujer_2010/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4248475
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_concejal_mujer_2010/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 180478
      sha256: "b7e060c7ee42de7dfca5c79b0972f6f78cc910c499412c589347d002c6362141"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concejal_mujer_2010/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concejal_mujer_2010/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concejal_mujer_2010/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Mujeres Concejalas por Departamento 2010, Bolivia

El mapa muestra el porcentaje de mujeres que son Concejalas en la participación política, solo el departamento de Pando tiene  mayor porcentaje en relación a los 8 departamentos, fue elaborado por el Instituto Nacional de Estadística con información del Tribunal Supremo Electoral.

## Ficha técnica

- **Capa original:** `geonode:concejal_mujer_2010`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_concejal_mujer_2010`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_concejal_mujer_2010)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concejal_mujer_2010/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_concejal_mujer_2010) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_concejal_mujer_2010`).
[^metadata]: Metadatos de geonode:concejal_mujer_2010 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concejal_mujer_2010/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_concejal_mujer_2010/datapackage.json`).
