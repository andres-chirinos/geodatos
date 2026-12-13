---
type: "Dataset"
title: "Subestaciones eléctricas de Bolivia_ 2018"
description: "El mapa muestra la distribución espacial de subestaciones eléctricas en el territorio nacional, instalaciones destinadas a derivar circuitos de potencia y a modificar y establecer los niveles de tensión de cada infraestructura eléctrica, facilitando el transporte y distribución de la energía eléctr…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_2018/metadata.json"
    title: "Metadatos de geonode:subestaciones_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Subestaciones eléctricas de Bolivia_ 2018"
    alt_label:
      - "geonode:subestaciones_2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15573
      sha256: "5158ebc5c056654ddf7116f13fcf39ae013794dcfe1bf55cec1eb61e9b3849c9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 66460
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26997
      sha256: "c2c5fba777a269a53dcc742b02318b496b5d52050c76175c00a5054b2ef7ca6d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.721375, -60.968208, -14.339334]
---

# Subestaciones eléctricas de Bolivia_ 2018

El mapa muestra la distribución espacial de subestaciones eléctricas en el territorio nacional, instalaciones destinadas a derivar circuitos de potencia y a modificar y establecer los niveles de tensión de cada infraestructura eléctrica, facilitando el transporte y distribución de la energía eléctrica de cada región, a escala 1:4.500.000. Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a marzo de 2018.

## Ficha técnica

- **Capa original:** `geonode:subestaciones_2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_2018)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 208
- **Extensión WGS84:** `[-69.034084, -22.721375, -60.968208, -14.339334]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones_2018`).
[^metadata]: Metadatos de geonode:subestaciones_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones_2018/datapackage.json`).
