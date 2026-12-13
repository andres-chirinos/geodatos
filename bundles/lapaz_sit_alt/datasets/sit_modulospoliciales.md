---
type: "Dataset"
title: "modulos policiales"
description: "Capa vectorial sit:modulospoliciales de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_modulospoliciales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_modulospoliciales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_modulospoliciales/metadata.json"
    title: "Metadatos de sit:modulospoliciales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_modulospoliciales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "modulos policiales"
    alt_label:
      - "sit:modulospoliciales"
      - "geodatosbolivia_lapaz_sit_alt_sit_modulospoliciales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_modulospoliciales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13804
      sha256: "a124c1d9bbf089e41f992df3b23cb7239cdb4801eaac90c56aa6cff081c6bab9"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_modulospoliciales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49909
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_modulospoliciales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25433
      sha256: "8bfcdcfc856298ea5284ed31f459ae4c19b864d1f371da984d57491ee0070553"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_modulospoliciales/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_modulospoliciales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_modulospoliciales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.166179, -16.572829, -68.047274, -16.096695]
---

# modulos policiales

Capa vectorial sit:modulospoliciales de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:modulospoliciales`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_modulospoliciales`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_modulospoliciales)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 106
- **Extensión WGS84:** `[-68.166179, -16.572829, -68.047274, -16.096695]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_modulospoliciales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_modulospoliciales) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_modulospoliciales`).
[^metadata]: Metadatos de sit:modulospoliciales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_modulospoliciales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_modulospoliciales/datapackage.json`).
