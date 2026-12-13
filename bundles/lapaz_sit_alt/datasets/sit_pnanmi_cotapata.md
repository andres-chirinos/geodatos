---
type: "Dataset"
title: "Parque nacional Cotapata"
description: "Parque nacional y area natural de manejo integrado Cotapata. DS 23547 del 09/07/1993."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_pnanmi_cotapata"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_pnanmi_cotapata)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pnanmi_cotapata/metadata.json"
    title: "Metadatos de sit:pnanmi_cotapata en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pnanmi_cotapata/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-03T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Parque nacional Cotapata"
    alt_label:
      - "sit:pnanmi_cotapata"
      - "geodatosbolivia_lapaz_sit_alt_sit_pnanmi_cotapata"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_pnanmi_cotapata/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16921
      sha256: "d95ade6286a3d632c0b19342bf500e6422482f329b27dfc3f39bc2a0a3b8d202"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_pnanmi_cotapata/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41569
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_pnanmi_cotapata/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25444
      sha256: "a8864403ed01835cf22fc09cd30af34097bd519d3c4b2615a325c1206b4403ec"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pnanmi_cotapata/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pnanmi_cotapata/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pnanmi_cotapata/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.093651, -16.333323, -67.750131, -16.091838]
---

# Parque nacional Cotapata

Parque nacional y area natural de manejo integrado Cotapata. DS 23547 del 09/07/1993.

## Ficha técnica

- **Capa original:** `sit:pnanmi_cotapata`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_pnanmi_cotapata`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_pnanmi_cotapata)[^archive]
- **Fecha de archivado:** `2026-09-03`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.093651, -16.333323, -67.750131, -16.091838]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pnanmi_cotapata/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_pnanmi_cotapata) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_pnanmi_cotapata`).
[^metadata]: Metadatos de sit:pnanmi_cotapata en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pnanmi_cotapata/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_pnanmi_cotapata/datapackage.json`).
