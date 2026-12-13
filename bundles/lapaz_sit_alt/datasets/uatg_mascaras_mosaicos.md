---
type: "Dataset"
title: "Poligonos de mascaras mosaicos"
description: "Poligonos de vuelo de drones"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_uatg_mascaras_mosaicos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_uatg_mascaras_mosaicos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_mascaras_mosaicos/metadata.json"
    title: "Metadatos de uatg:mascaras_mosaicos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_mascaras_mosaicos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Poligonos de mascaras mosaicos"
    alt_label:
      - "uatg:mascaras_mosaicos"
      - "geodatosbolivia_lapaz_sit_alt_uatg_mascaras_mosaicos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_uatg_mascaras_mosaicos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 589497
      sha256: "7cf1df22ed4b16243c94653a7cec8d64d54e85825215880cd3395d31c2d02cc2"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_uatg_mascaras_mosaicos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1577761
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_uatg_mascaras_mosaicos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 238123
      sha256: "6ea1db12e86f9b54444fc0f7a7004221f3c3e751ea0d1587c44bcdb20659a245"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_mascaras_mosaicos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_mascaras_mosaicos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_mascaras_mosaicos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169635, -16.605176, -68.018047, -16.400999]
---

# Poligonos de mascaras mosaicos

Poligonos de vuelo de drones

## Ficha técnica

- **Capa original:** `uatg:mascaras_mosaicos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_uatg_mascaras_mosaicos`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_uatg_mascaras_mosaicos)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 578
- **Extensión WGS84:** `[-68.169635, -16.605176, -68.018047, -16.400999]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_mascaras_mosaicos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_uatg_mascaras_mosaicos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_uatg_mascaras_mosaicos`).
[^metadata]: Metadatos de uatg:mascaras_mosaicos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_mascaras_mosaicos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_mascaras_mosaicos/datapackage.json`).
