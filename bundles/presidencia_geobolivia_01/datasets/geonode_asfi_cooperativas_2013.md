---
type: "Dataset"
title: "Ubicación de cooperativas de ahorro y crédito en Bolivia_ 2013"
description: "El mapa muestra la distribución espacial de los agencias, puntos de atención, sucursales, ventanillas de atención y cajeros automáticos de las entidades financieras conocidas como Cooperativas que brindan servicios de crédito y fomento a pequeñas empresas en Bolivia. Elaborado por la Autoridad de S…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asfi_cooperativas_2013"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_asfi_cooperativas_2013)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_cooperativas_2013/metadata.json"
    title: "Metadatos de geonode:asfi_cooperativas_2013 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_cooperativas_2013/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de cooperativas de ahorro y crédito en Bolivia_ 2013"
    alt_label:
      - "geonode:asfi_cooperativas_2013"
      - "geodatosbolivia_presidencia_geobolivia_geonode_asfi_cooperativas_2013"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asfi_cooperativas_2013/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 26888
      sha256: "e254d40f23ae0ad6eb5031eed00f926d32d251ecb10fa0efec2f3083d222acb3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asfi_cooperativas_2013/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 121181
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_asfi_cooperativas_2013/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27366
      sha256: "716e0eab3b31abfc417e995ce72166ffdc973e92a5c8e0e0cd707147ef12ccc6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_cooperativas_2013/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_cooperativas_2013/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_cooperativas_2013/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.753994, -22.735189, -57.710758, -10.810206]
---

# Ubicación de cooperativas de ahorro y crédito en Bolivia_ 2013

El mapa muestra la distribución espacial de los agencias, puntos de atención, sucursales, ventanillas de atención y cajeros automáticos de las entidades financieras conocidas como Cooperativas que brindan servicios de crédito y fomento a pequeñas empresas en Bolivia. Elaborado por la Autoridad de Supervisión del Sistema Financiero (ASFI) con datos actualizados a mayo de 2013.

## Ficha técnica

- **Capa original:** `geonode:asfi_cooperativas_2013`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_asfi_cooperativas_2013`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asfi_cooperativas_2013)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 231
- **Extensión WGS84:** `[-68.753994, -22.735189, -57.710758, -10.810206]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_cooperativas_2013/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_asfi_cooperativas_2013) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_asfi_cooperativas_2013`).
[^metadata]: Metadatos de geonode:asfi_cooperativas_2013 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_cooperativas_2013/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_asfi_cooperativas_2013/datapackage.json`).
