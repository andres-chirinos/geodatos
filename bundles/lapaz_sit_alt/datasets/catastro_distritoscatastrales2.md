---
type: "Dataset"
title: "Distritos Catastrales Urbano"
description: "Distritos Catastrales Urbanos"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales2/metadata.json"
    title: "Metadatos de catastro:distritoscatastrales2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distritos Catastrales Urbano"
    alt_label:
      - "catastro:distritoscatastrales2"
      - "geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 111581
      sha256: "874e1746156054802e630e934344cc23002fd7bb2967c2fab3c141e43977e354"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 331730
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 71985
      sha256: "b18984f26281347e6a779ead504e304cdaef9ffd7320fb408b467f2561cb32d2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171159, -16.60844, -68.01973, -16.42464]
---

# Distritos Catastrales Urbano

Distritos Catastrales Urbanos

## Ficha técnica

- **Capa original:** `catastro:distritoscatastrales2`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales2`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales2)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-68.171159, -16.60844, -68.01973, -16.42464]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales2) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_distritoscatastrales2`).
[^metadata]: Metadatos de catastro:distritoscatastrales2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_distritoscatastrales2/datapackage.json`).
