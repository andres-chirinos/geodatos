---
type: "Dataset"
title: "Area protegida Sector Chucura"
description: "Capa vectorial sit:ap_sector_chucura de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ap_sector_chucura"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ap_sector_chucura)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ap_sector_chucura/metadata.json"
    title: "Metadatos de sit:ap_sector_chucura en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ap_sector_chucura/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Area protegida Sector Chucura"
    alt_label:
      - "sit:ap_sector_chucura"
      - "geodatosbolivia_lapaz_sit_alt_sit_ap_sector_chucura"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ap_sector_chucura/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3577
      sha256: "b67af838f9e65aff9dbd3e5afe9861859c65d20ec24ade7ac6a3124f5b7753e1"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ap_sector_chucura/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3071
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ap_sector_chucura/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20956
      sha256: "ca158adbb76904fbfd9b050eaf8cedb6ce31cef0e2f6f296ade322c1d275137f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ap_sector_chucura/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ap_sector_chucura/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ap_sector_chucura/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.078726, -16.322354, -67.888829, -16.210549]
---

# Area protegida Sector Chucura

Capa vectorial sit:ap_sector_chucura de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:ap_sector_chucura`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_ap_sector_chucura`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ap_sector_chucura)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.078726, -16.322354, -67.888829, -16.210549]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ap_sector_chucura/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ap_sector_chucura) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ap_sector_chucura`).
[^metadata]: Metadatos de sit:ap_sector_chucura en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ap_sector_chucura/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ap_sector_chucura/datapackage.json`).
