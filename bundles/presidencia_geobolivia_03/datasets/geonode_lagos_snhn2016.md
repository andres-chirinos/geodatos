---
type: "Dataset"
title: "Lagos y Lagunas, Bolivia 2016"
description: "El mapa muestra los lagos y lagunas permanentes e intermitentes en las tres cuencas hidrográficas del Estado Plurinacional de Bolivia, información del Servicio Nacional de Hidrografía Nacional y actualizado al año 2015."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lagos_snhn2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lagos_snhn2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lagos_snhn2016/metadata.json"
    title: "Metadatos de geonode:lagos_snhn2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lagos_snhn2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lagos y Lagunas, Bolivia 2016"
    alt_label:
      - "geonode:lagos_snhn2016"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lagos_snhn2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lagos_snhn2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18087507
      sha256: "cc82d2a36b92285c694b242842e4a0b9cea13e5ffc5a0435cae3c52b8ac02c3c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lagos_snhn2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 64833554
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lagos_snhn2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1455948
      sha256: "29f60e6f6c028a1c8c82dd39e447a118b9d9fdc4088e0db9321bf6e38df3a1bd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lagos_snhn2016/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lagos_snhn2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lagos_snhn2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.971254, -22.874583, -57.440197, -9.752957]
---

# Lagos y Lagunas, Bolivia 2016

El mapa muestra los lagos y lagunas permanentes e intermitentes en las tres cuencas hidrográficas del Estado Plurinacional de Bolivia, información del Servicio Nacional de Hidrografía Nacional y actualizado al año 2015.

## Ficha técnica

- **Capa original:** `geonode:lagos_snhn2016`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lagos_snhn2016`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lagos_snhn2016)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8509
- **Extensión WGS84:** `[-69.971254, -22.874583, -57.440197, -9.752957]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lagos_snhn2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lagos_snhn2016) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lagos_snhn2016`).
[^metadata]: Metadatos de geonode:lagos_snhn2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lagos_snhn2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lagos_snhn2016/datapackage.json`).
