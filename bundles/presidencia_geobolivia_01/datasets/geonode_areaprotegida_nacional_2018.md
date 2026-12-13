---
type: "Dataset"
title: "Mapa de áreas protegidas nacionales de Bolivia_ 2018"
description: "Este mapa muestra la distribución geográfica de 22 áreas protegidas y 11 categorías a nivel nacional administradas por el Servicio Nacional de Áreas Protegidas (SERNAP), delimitando áreas naturales sin o con poca intervención humana, dedicadas a la protección y mantenimiento de la biodiversidad, re…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areaprotegida_nacional_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areaprotegida_nacional_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areaprotegida_nacional_2018/metadata.json"
    title: "Metadatos de geonode:areaprotegida_nacional_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areaprotegida_nacional_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de áreas protegidas nacionales de Bolivia_ 2018"
    alt_label:
      - "geonode:areaprotegida_nacional_2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_areaprotegida_nacional_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areaprotegida_nacional_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 863248
      sha256: "bd1cc54b45196738ba9f20e10b784dccd10cfaf4e7e0de9cdd3ed4334cf00762"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areaprotegida_nacional_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2252034
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_areaprotegida_nacional_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 107723
      sha256: "ba65800eaef0d4aadff594937f1e4055c3aa8ac5263bd91a55722962b3dd9b55"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areaprotegida_nacional_2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areaprotegida_nacional_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areaprotegida_nacional_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.361466, -22.9007, -57.454202, -11.278329]
---

# Mapa de áreas protegidas nacionales de Bolivia_ 2018

Este mapa muestra la distribución geográfica de 22 áreas protegidas y 11 categorías a nivel nacional administradas por el Servicio Nacional de Áreas Protegidas (SERNAP), delimitando áreas naturales sin o con poca intervención humana, dedicadas a la protección y mantenimiento de la biodiversidad, recursos naturales y rasgos culturales, declaradas bajo protección del Estado por norma. Elaborado por el SERNAP con datos de categoría, nombre y base legal, actualizados al 31 de mayo de 2018 a escala 1:1000000

## Ficha técnica

- **Capa original:** `geonode:areaprotegida_nacional_2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_areaprotegida_nacional_2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areaprotegida_nacional_2018)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 67
- **Extensión WGS84:** `[-69.361466, -22.9007, -57.454202, -11.278329]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areaprotegida_nacional_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_areaprotegida_nacional_2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_areaprotegida_nacional_2018`).
[^metadata]: Metadatos de geonode:areaprotegida_nacional_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areaprotegida_nacional_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_areaprotegida_nacional_2018/datapackage.json`).
