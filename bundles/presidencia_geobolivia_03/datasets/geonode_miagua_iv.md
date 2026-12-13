---
type: "Dataset"
title: "Localización de Proyectos Mi Agua IV Bolivia_ 2017"
description: "En el mapa se muestra la ubicación de los proyectos de agua potable y riego del Programa MIAGUA IV ejecutados a través del FPS en sus programas de inversión, datos proporcionados por el Fondo Nacional de Inversión Productiva y Social (FPS)."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_miagua_iv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_miagua_iv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_iv/metadata.json"
    title: "Metadatos de geonode:miagua_iv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_iv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Proyectos Mi Agua IV Bolivia_ 2017"
    alt_label:
      - "geonode:miagua_iv"
      - "geodatosbolivia_presidencia_geobolivia_geonode_miagua_iv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_miagua_iv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18924
      sha256: "c35a4c230232e258acb2c547a87a99a7bf1a67a987caa67b701f2e836f61b825"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_miagua_iv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 64129
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_miagua_iv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26935
      sha256: "2f740240d6305d29f2632d903895355b05d2371ead6af694648c7e3d76e92c47"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_iv/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_iv/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_iv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.277011, -22.741675, -58.415219, -10.058056]
---

# Localización de Proyectos Mi Agua IV Bolivia_ 2017

En el mapa se muestra la ubicación de los proyectos de agua potable y riego del Programa MIAGUA IV ejecutados a través del FPS en sus programas de inversión, datos proporcionados por el Fondo Nacional de Inversión Productiva y Social (FPS).

## Ficha técnica

- **Capa original:** `geonode:miagua_iv`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_miagua_iv`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_miagua_iv)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 194
- **Extensión WGS84:** `[-69.277011, -22.741675, -58.415219, -10.058056]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_iv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_miagua_iv) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_miagua_iv`).
[^metadata]: Metadatos de geonode:miagua_iv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_iv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_miagua_iv/datapackage.json`).
