---
type: "Dataset"
title: "Edificios administrativos GAMLP"
description: "Edificios administrativos del GAMLP"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_edificios_administrativos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_edificios_administrativos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_edificios_administrativos/metadata.json"
    title: "Metadatos de ubi:edificios_administrativos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_edificios_administrativos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Edificios administrativos GAMLP"
    alt_label:
      - "ubi:edificios_administrativos"
      - "geodatosbolivia_lapaz_sit_alt_ubi_edificios_administrativos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_edificios_administrativos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8571
      sha256: "a35779c4d9736ebbc7ef500e06219d34a0bfc73083fdee11a8f33e275ff6abd2"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_edificios_administrativos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23745
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_edificios_administrativos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26190
      sha256: "4333dd747e47991b2b312bbae7b0a580ab55d04186671df3c28da2c35619b73e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_edificios_administrativos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_edificios_administrativos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_edificios_administrativos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.151802, -16.57415, -68.072129, -16.468897]
---

# Edificios administrativos GAMLP

Edificios administrativos del GAMLP

## Ficha técnica

- **Capa original:** `ubi:edificios_administrativos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_ubi_edificios_administrativos`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_edificios_administrativos)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-68.151802, -16.57415, -68.072129, -16.468897]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_edificios_administrativos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_edificios_administrativos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_edificios_administrativos`).
[^metadata]: Metadatos de ubi:edificios_administrativos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_edificios_administrativos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_edificios_administrativos/datapackage.json`).
