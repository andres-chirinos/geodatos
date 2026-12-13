---
type: "Dataset"
title: "Limite demanda Municipal"
description: "Limite jurisdiccional presentado por el GAMLP ante la Gobernación."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_limitedemanda"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_limitedemanda)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_limitedemanda/metadata.json"
    title: "Metadatos de lapaz:limitedemanda en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_limitedemanda/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Limite demanda Municipal"
    alt_label:
      - "lapaz:limitedemanda"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_limitedemanda"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_limitedemanda/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24955
      sha256: "74de18bc54c184f48a47bdfa6466ebf83dea93eccf81c4c9f03f9b6d8ef9b8a1"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_limitedemanda/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 58674
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_limitedemanda/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27617
      sha256: "6f50fb493c75b4fe0237c0ff3bbdf71a10e603f4042634dc264a4caf739af2b3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_limitedemanda/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_limitedemanda/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_limitedemanda/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261311, -16.661835, -67.623275, -15.496823]
---

# Limite demanda Municipal

Limite jurisdiccional presentado por el GAMLP ante la Gobernación.

## Ficha técnica

- **Capa original:** `lapaz:limitedemanda`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_limitedemanda`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_limitedemanda)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-68.261311, -16.661835, -67.623275, -15.496823]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_limitedemanda/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_limitedemanda) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_limitedemanda`).
[^metadata]: Metadatos de lapaz:limitedemanda en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_limitedemanda/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_limitedemanda/datapackage.json`).
