---
type: "Dataset"
title: "Zonas referenciales"
description: "Capa vectorial lapaz:nombre_zonas2 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_nombre_zonas2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_nombre_zonas2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_nombre_zonas2/metadata.json"
    title: "Metadatos de lapaz:nombre_zonas2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_nombre_zonas2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas referenciales"
    alt_label:
      - "lapaz:nombre_zonas2"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_nombre_zonas2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_nombre_zonas2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8092
      sha256: "540ff9ee8438012e2ccce5a8e6c6bf0d4df8d00135e0f7c825e4744f9e73b809"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_nombre_zonas2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27140
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_nombre_zonas2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23656
      sha256: "c8d2ff86594a718321e247b29d60f77b6d1fca98c912583ab5ec7c13bae6e36e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_nombre_zonas2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_nombre_zonas2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_nombre_zonas2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.166957, -16.597028, -68.02996, -16.445331]
---

# Zonas referenciales

Capa vectorial lapaz:nombre_zonas2 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:nombre_zonas2`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_nombre_zonas2`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_nombre_zonas2)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 118
- **Extensión WGS84:** `[-68.166957, -16.597028, -68.02996, -16.445331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_nombre_zonas2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_nombre_zonas2) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_nombre_zonas2`).
[^metadata]: Metadatos de lapaz:nombre_zonas2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_nombre_zonas2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_nombre_zonas2/datapackage.json`).
