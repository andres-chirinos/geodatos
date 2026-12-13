---
type: "Dataset"
title: "Cobertura Municipal de Energía Eléctrica Censo 2001, Bolivia"
description: "El mapa muestra la Cobertura del Servicio de Energía Eléctrica de Bolivia a nivel Municipal en porcentajes, elaborado a partir de los datos oficiales del Censo Nacional de Población y Vivienda 2001, publicados por el Instituto Nacional de Estadística INE. Información obtenida del Ministerio de Ener…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ine_2001_cobertura"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ine_2001_cobertura)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ine_2001_cobertura/metadata.json"
    title: "Metadatos de geonode:ine_2001_cobertura en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ine_2001_cobertura/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura Municipal de Energía Eléctrica Censo 2001, Bolivia"
    alt_label:
      - "geonode:ine_2001_cobertura"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ine_2001_cobertura"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ine_2001_cobertura/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9629334
      sha256: "6dff84f4246e204a945571a9a00106d48e6c41de55295322fad66c3dc4f8058d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ine_2001_cobertura/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24887083
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ine_2001_cobertura/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1940976
      sha256: "ed4de458734d4fc596996087e7e61752155efd9e052bd7a50fd321952b2fc665"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ine_2001_cobertura/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ine_2001_cobertura/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ine_2001_cobertura/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Cobertura Municipal de Energía Eléctrica Censo 2001, Bolivia

El mapa muestra la Cobertura del Servicio de Energía Eléctrica de Bolivia a nivel Municipal en porcentajes, elaborado a partir de los datos oficiales del Censo Nacional de Población y Vivienda 2001, publicados por el Instituto Nacional de Estadística INE. Información obtenida del Ministerio de Energías en fecha 22 de noviembre del 2017.

## Ficha técnica

- **Capa original:** `geonode:ine_2001_cobertura`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ine_2001_cobertura`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ine_2001_cobertura)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 484
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ine_2001_cobertura/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ine_2001_cobertura) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ine_2001_cobertura`).
[^metadata]: Metadatos de geonode:ine_2001_cobertura en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ine_2001_cobertura/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ine_2001_cobertura/datapackage.json`).
