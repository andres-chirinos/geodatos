---
type: "Dataset"
title: "Subestaciones eléctricas de Bolivia_2016"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_subestaciones)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones/metadata.json"
    title: "Metadatos de geonode:subestaciones en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Subestaciones eléctricas de Bolivia_2016"
    alt_label:
      - "geonode:subestaciones"
      - "geodatosbolivia_presidencia_geobolivia_geonode_subestaciones"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15529
      sha256: "ca85d371c9ab9d04ed3250531a82bb9f5c229a9d9ae2fdfdb3bf63bc8828f0e6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 65777
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26568
      sha256: "ea0b992df56bac49b8ec676b5c84e49d6724c97c041c49e5b5bbb3d94bf34bf9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.721375, -60.968208, -14.340118]
---

# Subestaciones eléctricas de Bolivia_2016

El mapa muestra la distribución espacial de sub-estaciones eléctricas en el territorio nacional, instalaciones destinadas a derivar circuitos de potencia y a modificar y establecer los niveles de tensión de cada infraestructura eléctrica, facilitando el transporte y distribución de la energía eléctrica de cada región. Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a marzo de 2016 a escala 1:4500000.

## Ficha técnica

- **Capa original:** `geonode:subestaciones`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_subestaciones`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 198
- **Extensión WGS84:** `[-69.034084, -22.721375, -60.968208, -14.340118]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_subestaciones) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subestaciones`).
[^metadata]: Metadatos de geonode:subestaciones en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subestaciones/datapackage.json`).
