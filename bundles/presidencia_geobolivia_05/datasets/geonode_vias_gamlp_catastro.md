---
type: "Dataset"
title: "Vías de la Ciudad Nuestra Señora de La Paz, Bolivia"
description: "El mapa muestra las vías que conforman la ciudad de Nuestra Señora de La Paz, información obtenida del Gobierno Autónomo Municipal de La Paz a fecha noviembre del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_gamlp_catastro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vias_gamlp_catastro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_gamlp_catastro/metadata.json"
    title: "Metadatos de geonode:vias_gamlp_catastro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_gamlp_catastro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vías de la Ciudad Nuestra Señora de La Paz, Bolivia"
    alt_label:
      - "geonode:vias_gamlp_catastro"
      - "geodatosbolivia_presidencia_geobolivia_geonode_vias_gamlp_catastro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_gamlp_catastro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2900026
      sha256: "62ad8143291e54f4087364739afb8f0b852168937f1ed77374cf2bd14d908f0a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_gamlp_catastro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12432549
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vias_gamlp_catastro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 789527
      sha256: "62fc771dc64af6d3ffb0feb0a64632d5f26137e954e053f1e1e0f064e1294caf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_gamlp_catastro/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_gamlp_catastro/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_gamlp_catastro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.242745, -16.608227, -67.727811, -15.862958]
---

# Vías de la Ciudad Nuestra Señora de La Paz, Bolivia

El mapa muestra las vías que conforman la ciudad de Nuestra Señora de La Paz, información obtenida del Gobierno Autónomo Municipal de La Paz a fecha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:vias_gamlp_catastro`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_vias_gamlp_catastro`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_gamlp_catastro)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26060
- **Extensión WGS84:** `[-68.242745, -16.608227, -67.727811, -15.862958]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_gamlp_catastro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vias_gamlp_catastro) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vias_gamlp_catastro`).
[^metadata]: Metadatos de geonode:vias_gamlp_catastro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_gamlp_catastro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vias_gamlp_catastro/datapackage.json`).
