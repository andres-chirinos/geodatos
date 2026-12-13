---
type: "Dataset"
title: "Ocupación Principal de la Población Según Macrodistrito, Anuario Estadístico 2018"
description: "El mapa presenta información sobre el porcentaje de la población ocupada según su ocupación principal, (industria manufacturera, venta y reparaciones, transporte, servicios inmobiliarios y de alquiler, administración pública defensa y seguridad social, educación) según macrodistritos. Elaborado por…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ocupacion_principal_de_la_poblacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ocupacion_principal_de_la_poblacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ocupacion_principal_de_la_poblacion/metadata.json"
    title: "Metadatos de geonode:ocupacion_principal_de_la_poblacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ocupacion_principal_de_la_poblacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ocupación Principal de la Población Según Macrodistrito, Anuario Estadístico 2018"
    alt_label:
      - "geonode:ocupacion_principal_de_la_poblacion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ocupacion_principal_de_la_poblacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ocupacion_principal_de_la_poblacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 128712
      sha256: "7f1c9a8564e989283b75d50beb761acd68fa2c442e438231e86ce957fef23ae0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ocupacion_principal_de_la_poblacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 389472
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ocupacion_principal_de_la_poblacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48725
      sha256: "0c7bf88778f499fefa7f8981fac7972db52f5d07b4b1d2fbd03881a960f867e4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ocupacion_principal_de_la_poblacion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ocupacion_principal_de_la_poblacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ocupacion_principal_de_la_poblacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.608977, -67.623439, -15.496734]
---

# Ocupación Principal de la Población Según Macrodistrito, Anuario Estadístico 2018

El mapa presenta información sobre el porcentaje de la población ocupada según su ocupación principal, (industria manufacturera, venta y reparaciones, transporte, servicios inmobiliarios y de alquiler, administración pública defensa y seguridad social, educación) según macrodistritos. Elaborado por la Dirección de Investigación e Información Municipal. Dato obtenido de su geoportal IDE La Paz en el mes de octubre 2022.

## Ficha técnica

- **Capa original:** `geonode:ocupacion_principal_de_la_poblacion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ocupacion_principal_de_la_poblacion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ocupacion_principal_de_la_poblacion)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.261104, -16.608977, -67.623439, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ocupacion_principal_de_la_poblacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ocupacion_principal_de_la_poblacion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ocupacion_principal_de_la_poblacion`).
[^metadata]: Metadatos de geonode:ocupacion_principal_de_la_poblacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ocupacion_principal_de_la_poblacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ocupacion_principal_de_la_poblacion/datapackage.json`).
