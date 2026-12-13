---
type: "Dataset"
title: "Subestaciones eléctricas de Bolivia_ 2017"
description: "El mapa muestra la distribución espacial de sub-estaciones eléctricas en el territorio nacional, instalaciones destinadas a derivar circuitos de potencia y a modificar y establecer los niveles de tensión de cada infraestructura eléctrica, facilitando el transporte y distribución de la energía eléct…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_2017/metadata.json"
    title: "Metadatos de geonode:subestaciones_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Subestaciones eléctricas de Bolivia_ 2017"
    alt_label:
      - "geonode:subestaciones_2017"
      - "geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16090
      sha256: "86d48a24cb2a899c855406253f4ea09f8441950e974ff2809794ed8cd8871b35"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 65933
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28354
      sha256: "8ece724e84d5066d4c6fa55771f98c9df261cef30f405c9059bde94efbe60720"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_2017/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.721375, -60.968208, -14.340118]
---

# Subestaciones eléctricas de Bolivia_ 2017

El mapa muestra la distribución espacial de sub-estaciones eléctricas en el territorio nacional, instalaciones destinadas a derivar circuitos de potencia y a modificar y establecer los niveles de tensión de cada infraestructura eléctrica, facilitando el transporte y distribución de la energía eléctrica de cada región. Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a marzo de 2017 a escala 1:4500000.

## Ficha técnica

- **Capa original:** `geonode:subestaciones_2017`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_2017`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_2017)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 204
- **Extensión WGS84:** `[-69.034084, -22.721375, -60.968208, -14.340118]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_2017) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_2017`).
[^metadata]: Metadatos de geonode:subestaciones_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_2017/datapackage.json`).
