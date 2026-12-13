---
type: "Dataset"
title: "Ubicación de Fondos Financieros Privados - FFPs en Bolivia_ 2012"
description: "El mapa muestra la distribución espacial de los puntos de atención de las entidades financieras conocidas como Fondos Financieros Privados - FFPs en Bolivia. Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados al año 2012."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ffps"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ffps)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ffps/metadata.json"
    title: "Metadatos de geonode:ffps en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ffps/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de Fondos Financieros Privados - FFPs en Bolivia_ 2012"
    alt_label:
      - "geonode:ffps"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ffps"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ffps/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 34211
      sha256: "2a4f61fc558dd238711c854d2d62df2cd20222dd2e8c41ade235349414c12c47"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ffps/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 249636
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ffps/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32169
      sha256: "0279ded3e9d0be4006374b41c9ed4a0433038347c0f4ff968ef3c20f77a42cb4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ffps/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ffps/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ffps/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.252369, -22.734722, -57.710811, -10.818889]
---

# Ubicación de Fondos Financieros Privados - FFPs en Bolivia_ 2012

El mapa muestra la distribución espacial de los puntos de atención de las entidades financieras conocidas como Fondos Financieros Privados - FFPs en Bolivia. Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados al año 2012.

## Ficha técnica

- **Capa original:** `geonode:ffps`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ffps`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ffps)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 681
- **Extensión WGS84:** `[-69.252369, -22.734722, -57.710811, -10.818889]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ffps/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ffps) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ffps`).
[^metadata]: Metadatos de geonode:ffps en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ffps/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ffps/datapackage.json`).
