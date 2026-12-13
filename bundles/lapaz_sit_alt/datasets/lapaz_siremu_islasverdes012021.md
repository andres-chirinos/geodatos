---
type: "Dataset"
title: "islasverdes012021"
description: "Capa vectorial lapaz:siremu_islasverdes012021 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_siremu_islasverdes012021"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_siremu_islasverdes012021)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_siremu_islasverdes012021/metadata.json"
    title: "Metadatos de lapaz:siremu_islasverdes012021 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_siremu_islasverdes012021/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "islasverdes012021"
    alt_label:
      - "lapaz:siremu_islasverdes012021"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_siremu_islasverdes012021"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_siremu_islasverdes012021/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5300
      sha256: "ee9bdee1fdcf35e29a7e27b3686e4b668cbcb229f3b420698ad9ce84d78b9328"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_siremu_islasverdes012021/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12037
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_siremu_islasverdes012021/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20000
      sha256: "d51f50a5f9fe6be23e30a6ecac76ef7d86fca3493c47558377c96746143f7d3e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_siremu_islasverdes012021/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_siremu_islasverdes012021/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_siremu_islasverdes012021/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165741, -16.572236, -68.042013, -16.453366]
---

# islasverdes012021

Capa vectorial lapaz:siremu_islasverdes012021 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:siremu_islasverdes012021`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_siremu_islasverdes012021`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_siremu_islasverdes012021)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 43
- **Extensión WGS84:** `[-68.165741, -16.572236, -68.042013, -16.453366]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_siremu_islasverdes012021/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_siremu_islasverdes012021) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_siremu_islasverdes012021`).
[^metadata]: Metadatos de lapaz:siremu_islasverdes012021 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_siremu_islasverdes012021/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_siremu_islasverdes012021/datapackage.json`).
