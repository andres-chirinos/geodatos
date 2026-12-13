---
type: "Dataset"
title: "Ubicación de Entidades Bancarias en Bolivia_ 2016"
description: "El mapa muestra la distribución espacial de oficinas, agencias, puntos de atención, sucursales, ventanillas de atención y cajeros automáticos de las entidades financieras conocidas como Bancos, las cuales ofrecen servicios de ahorro y créditos en Bolivia . Elaborado por la Autoridad de Supervisión…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asfi2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_asfi2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi2016/metadata.json"
    title: "Metadatos de geonode:asfi2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de Entidades Bancarias en Bolivia_ 2016"
    alt_label:
      - "geonode:asfi2016"
      - "geodatosbolivia_presidencia_geobolivia_geonode_asfi2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asfi2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 557672
      sha256: "d979302fcff82988d7a8870235b45ed03014277143ec000c85aab358ca4598d2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asfi2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3152185
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asfi2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 107767
      sha256: "0ced90c95bdb574851abe15426738330d46010607c20ec803ec2b5fb9839e2b1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi2016/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.448425, -22.740442, -57.708106, -10.810206]
---

# Ubicación de Entidades Bancarias en Bolivia_ 2016

El mapa muestra la distribución espacial de oficinas, agencias, puntos de atención, sucursales, ventanillas de atención y cajeros automáticos de las entidades financieras conocidas como Bancos, las cuales ofrecen servicios de ahorro y créditos en Bolivia . Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados a junio de 2013.

## Ficha técnica

- **Capa original:** `geonode:asfi2016`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_asfi2016`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asfi2016)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6592
- **Extensión WGS84:** `[-69.448425, -22.740442, -57.708106, -10.810206]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_asfi2016) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asfi2016`).
[^metadata]: Metadatos de geonode:asfi2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi2016/datapackage.json`).
