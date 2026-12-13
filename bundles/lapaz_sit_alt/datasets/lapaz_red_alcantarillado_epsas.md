---
type: "Dataset"
title: "Red de Alcantarillado EPSAS"
description: "Red de alcantarillado - EPSAS"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_red_alcantarillado_epsas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_red_alcantarillado_epsas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_alcantarillado_epsas/metadata.json"
    title: "Metadatos de lapaz:red_alcantarillado_epsas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_alcantarillado_epsas/datapackage.json"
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
      - "geodatosbolivia_lapaz_sit_alt_lapaz_red_alcantarillado_epsas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_red_alcantarillado_epsas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3510428
      sha256: "69f2b8c1a67ac9c9d6080b578674830aea8246d8debbe6bec0a47fd266b8e1f9"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_red_alcantarillado_epsas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22731786
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_red_alcantarillado_epsas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1115785
      sha256: "1dd968a34d1d98d69004738425d1a1f2c63bc3c97693cf1261228dd9f334fe9b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_alcantarillado_epsas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_alcantarillado_epsas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_alcantarillado_epsas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.159941, -16.562728, -68.024428, -16.503025]
---

# Red de Alcantarillado EPSAS

Red de alcantarillado - EPSAS

## Ficha técnica

- **Capa original:** `lapaz:red_alcantarillado_epsas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_red_alcantarillado_epsas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_red_alcantarillado_epsas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100000
- **Extensión WGS84:** `[-68.159941, -16.562728, -68.024428, -16.503025]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_alcantarillado_epsas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_red_alcantarillado_epsas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_red_alcantarillado_epsas`).
[^metadata]: Metadatos de lapaz:red_alcantarillado_epsas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_alcantarillado_epsas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_red_alcantarillado_epsas/datapackage.json`).
