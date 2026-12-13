---
type: "Dataset"
title: "Sitios Arqueológicos 2026"
description: "Ubicación de los Sitios Arquelógicos 2018 y 2026, D.M. 0010/2026 fecha 13 de abril de 2026."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_arqueologico_sitios_2026"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_arqueologico_sitios_2026)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_arqueologico_sitios_2026/metadata.json"
    title: "Metadatos de sit:arqueologico_sitios_2026 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_arqueologico_sitios_2026/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sitios Arqueológicos 2026"
    alt_label:
      - "sit:arqueologico_sitios_2026"
      - "geodatosbolivia_lapaz_sit_alt_sit_arqueologico_sitios_2026"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_arqueologico_sitios_2026/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9293
      sha256: "7c32b68b626a19c72c0dd7bf72370ca12ea8db34be51325672f3dd12af357795"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_arqueologico_sitios_2026/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 60588
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_arqueologico_sitios_2026/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27528
      sha256: "9141fd4113656b9d0d76d282bebb4c3e764a083f15f3ad27870f362b4840bff2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_arqueologico_sitios_2026/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_arqueologico_sitios_2026/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_arqueologico_sitios_2026/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.155436, -16.549943, -68.02961, -16.428367]
---

# Sitios Arqueológicos 2026

Ubicación de los Sitios Arquelógicos 2018 y 2026, D.M. 0010/2026 fecha 13 de abril de 2026.

## Ficha técnica

- **Capa original:** `sit:arqueologico_sitios_2026`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_arqueologico_sitios_2026`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_arqueologico_sitios_2026)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 214
- **Extensión WGS84:** `[-68.155436, -16.549943, -68.02961, -16.428367]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_arqueologico_sitios_2026/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_arqueologico_sitios_2026) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_arqueologico_sitios_2026`).
[^metadata]: Metadatos de sit:arqueologico_sitios_2026 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_arqueologico_sitios_2026/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_arqueologico_sitios_2026/datapackage.json`).
