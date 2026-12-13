---
type: "Dataset"
title: "Catastro manzanas"
description: "Catastro Manzanas fuera de linea"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_manzanas_sc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_manzanas_sc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas_sc/metadata.json"
    title: "Metadatos de catastro:manzanas_SC en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas_sc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Catastro manzanas"
    alt_label:
      - "catastro:manzanas_SC"
      - "geodatosbolivia_lapaz_sit_alt_catastro_manzanas_sc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_manzanas_sc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13230292
      sha256: "d721762a613cf3795fcde2ceab3fdee2a509cd48c6683061a3753272fe30e997"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_manzanas_sc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 60774755
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_manzanas_sc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1897044
      sha256: "a80bc4d4392d799b57b993501fd9f9a185b4baa2b99f9f120d3e2c7643023a28"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas_sc/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas_sc/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas_sc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170934, -16.608152, -67.656207, -15.667501]
---

# Catastro manzanas

Catastro Manzanas fuera de linea

## Ficha técnica

- **Capa original:** `catastro:manzanas_SC`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_manzanas_sc`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_manzanas_sc)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 13201
- **Extensión WGS84:** `[-68.170934, -16.608152, -67.656207, -15.667501]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas_sc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_manzanas_sc) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_manzanas_sc`).
[^metadata]: Metadatos de catastro:manzanas_SC en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas_sc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas_sc/datapackage.json`).
