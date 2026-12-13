---
type: "Dataset"
title: "Red de Alcantarillado EPSAS"
description: "Red de alcantarillado - EPSAS"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_red_alcantarillado_epsas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_red_alcantarillado_epsas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_alcantarillado_epsas/metadata.json"
    title: "Metadatos de lapaz:red_alcantarillado_epsas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_alcantarillado_epsas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red de Alcantarillado EPSAS"
    alt_label:
      - "lapaz:red_alcantarillado_epsas"
      - "geodatosbolivia_lapaz_sit_lapaz_red_alcantarillado_epsas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_red_alcantarillado_epsas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 174568
      sha256: "b2b81de3f87a5709f94c473f99131493ecd0fe0622d1044cd5601c6a5ec9c000"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_red_alcantarillado_epsas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1148234
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_red_alcantarillado_epsas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 75146
      sha256: "29077b1f1ba0942c31b0a9c5de4d4548bee42dec51746eb10c60f66bcd7118ce"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_alcantarillado_epsas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_alcantarillado_epsas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_alcantarillado_epsas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.147727, -16.526375, -68.038925, -16.524268]
---

# Red de Alcantarillado EPSAS

Red de alcantarillado - EPSAS

## Ficha técnica

- **Capa original:** `lapaz:red_alcantarillado_epsas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_red_alcantarillado_epsas`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_red_alcantarillado_epsas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.147727, -16.526375, -68.038925, -16.524268]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_alcantarillado_epsas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_red_alcantarillado_epsas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_red_alcantarillado_epsas`).
[^metadata]: Metadatos de lapaz:red_alcantarillado_epsas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_alcantarillado_epsas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_red_alcantarillado_epsas/datapackage.json`).
