---
type: "Dataset"
title: "Mapa de zonificación de unidades de tierra de los valles interandinos del departamento de La Paz Bolivia"
description: "Este mapa muestra las unidades de tierra de los valles interandinos del departamento de La Paz Bolivia. Determinadas en base al análisis geomorfológico del relieve y fisiografía del terreno, que constituyen dos variables de importancia crucial para la evaluación de los recursos de la región. Produc…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_unidadestierra2000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_unidadestierra2000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_unidadestierra2000/metadata.json"
    title: "Metadatos de geonode:lp_vi_unidadestierra2000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_unidadestierra2000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de zonificación de unidades de tierra de los valles interandinos del departamento de La Paz Bolivia"
    alt_label:
      - "geonode:lp_vi_unidadestierra2000"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_unidadestierra2000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_unidadestierra2000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 380673
      sha256: "a850a60aed016813988604a78e22e222e873c95bdf60b574614be2140f7a3de1"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_unidadestierra2000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1129225
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_unidadestierra2000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 191341
      sha256: "62014617b0c1d487ede861d6fd6db50807935617b6869dc473418b4111bd65de"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_unidadestierra2000/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_unidadestierra2000/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_unidadestierra2000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.241634, -17.637599, -66.764097, -14.455035]
---

# Mapa de zonificación de unidades de tierra de los valles interandinos del departamento de La Paz Bolivia

Este mapa muestra las unidades de tierra de los valles interandinos del departamento de La Paz Bolivia. Determinadas en base al análisis geomorfológico del relieve y fisiografía del terreno, que constituyen dos variables de importancia crucial para la evaluación de los recursos de la región. Producido por el proyecto ZONISIG (Zonificacion Agroecológica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de cooperación en el año 2000, a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:lp_vi_unidadestierra2000`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_unidadestierra2000`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_unidadestierra2000)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 145
- **Extensión WGS84:** `[-69.241634, -17.637599, -66.764097, -14.455035]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_unidadestierra2000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_unidadestierra2000) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_unidadestierra2000`).
[^metadata]: Metadatos de geonode:lp_vi_unidadestierra2000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_unidadestierra2000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_unidadestierra2000/datapackage.json`).
