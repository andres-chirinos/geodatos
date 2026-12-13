---
type: "Dataset"
title: "Quemas San Juan 2011 red 114"
description: "Quemas reportadas a la red 114, operativo San Juan 2011."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_quemassanjuan_2011"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_quemassanjuan_2011)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_quemassanjuan_2011/metadata.json"
    title: "Metadatos de lapaz:quemassanjuan_2011 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_quemassanjuan_2011/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Quemas San Juan 2011 red 114"
    alt_label:
      - "lapaz:quemassanjuan_2011"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_quemassanjuan_2011"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_quemassanjuan_2011/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14070
      sha256: "07bb280dc4c83e9e2f17aeac315b00b9639c1f49a8a03f31c28f7dcb233ad9b5"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_quemassanjuan_2011/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49790
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_quemassanjuan_2011/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33390
      sha256: "9f1c2e3c98724dc09786121c48f79cb8ed6a3ed501cf9b1e359b499444f56b88"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_quemassanjuan_2011/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_quemassanjuan_2011/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_quemassanjuan_2011/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.161513, -16.560022, -68.036465, -16.458989]
---

# Quemas San Juan 2011 red 114

Quemas reportadas a la red 114, operativo San Juan 2011.

## Ficha técnica

- **Capa original:** `lapaz:quemassanjuan_2011`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_quemassanjuan_2011`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_quemassanjuan_2011)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 126
- **Extensión WGS84:** `[-68.161513, -16.560022, -68.036465, -16.458989]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_quemassanjuan_2011/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_quemassanjuan_2011) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_quemassanjuan_2011`).
[^metadata]: Metadatos de lapaz:quemassanjuan_2011 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_quemassanjuan_2011/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_quemassanjuan_2011/datapackage.json`).
