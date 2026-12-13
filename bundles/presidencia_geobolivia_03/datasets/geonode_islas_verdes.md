---
type: "Dataset"
title: "Islas Verdes"
description: "La capa muestra la localización de las Islas Verdes Móviles para acopiar residuos reciclables en la ciudad de La Paz. Dato obtenido del geoportal IDE La Paz en fecha octubre del 2022."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_islas_verdes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_islas_verdes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_islas_verdes/metadata.json"
    title: "Metadatos de geonode:islas_verdes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_islas_verdes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Islas Verdes"
    alt_label:
      - "geonode:islas_verdes"
      - "geodatosbolivia_presidencia_geobolivia_geonode_islas_verdes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_islas_verdes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5054
      sha256: "e6d137c0a3dd9e6a4d3449ee12571d573d71e08e252334934da0483cd1c3fae3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_islas_verdes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10379
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_islas_verdes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19727
      sha256: "bfe9dd49cd48c864f734364ffd4a8e60233a00a615d029892274376860933fa5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_islas_verdes/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_islas_verdes/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_islas_verdes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165741, -16.572236, -68.042013, -16.453366]
---

# Islas Verdes

La capa muestra la localización de las Islas Verdes Móviles para acopiar residuos reciclables en la ciudad de La Paz. Dato obtenido del geoportal IDE La Paz en fecha octubre del 2022.

## Ficha técnica

- **Capa original:** `geonode:islas_verdes`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_islas_verdes`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_islas_verdes)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 43
- **Extensión WGS84:** `[-68.165741, -16.572236, -68.042013, -16.453366]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_islas_verdes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_islas_verdes) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_islas_verdes`).
[^metadata]: Metadatos de geonode:islas_verdes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_islas_verdes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_islas_verdes/datapackage.json`).
