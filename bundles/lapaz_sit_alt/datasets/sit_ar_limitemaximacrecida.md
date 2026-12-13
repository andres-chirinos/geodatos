---
type: "Dataset"
title: "Aire de rio limite de maxima crecida"
description: "Limite de máxima crecida (lecho de rio)"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_limitemaximacrecida"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ar_limitemaximacrecida)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_limitemaximacrecida/metadata.json"
    title: "Metadatos de sit:ar_limitemaximacrecida en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_limitemaximacrecida/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Aire de rio limite de maxima crecida"
    alt_label:
      - "sit:ar_limitemaximacrecida"
      - "geodatosbolivia_lapaz_sit_alt_sit_ar_limitemaximacrecida"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_limitemaximacrecida/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1825678
      sha256: "45c6638c9a78e37f76f4afd9da3aa847d2fb541d6373bcaa280c8727a56547aa"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_limitemaximacrecida/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5312774
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_limitemaximacrecida/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 261383
      sha256: "7c5cba5c6fd140a7142fc7e4a21c07d66be23581ef07d1a837257736f25c19d7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_limitemaximacrecida/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_limitemaximacrecida/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_limitemaximacrecida/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167564, -16.615366, -68.006807, -16.403584]
---

# Aire de rio limite de maxima crecida

Limite de máxima crecida (lecho de rio)

## Ficha técnica

- **Capa original:** `sit:ar_limitemaximacrecida`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_ar_limitemaximacrecida`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_limitemaximacrecida)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 793
- **Extensión WGS84:** `[-68.167564, -16.615366, -68.006807, -16.403584]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_limitemaximacrecida/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ar_limitemaximacrecida) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_limitemaximacrecida`).
[^metadata]: Metadatos de sit:ar_limitemaximacrecida en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_limitemaximacrecida/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_limitemaximacrecida/datapackage.json`).
