---
type: "Dataset"
title: "OTBs POA SIM"
description: "Organizaciones Territoriales de Base para la Pogramacion de Operaciones Anuales."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_otbs_poa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_otbs_poa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbs_poa/metadata.json"
    title: "Metadatos de sit:otbs_poa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbs_poa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OTBs POA SIM"
    alt_label:
      - "sit:otbs_poa"
      - "geodatosbolivia_lapaz_sit_alt_sit_otbs_poa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_otbs_poa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 987410
      sha256: "fc189953051174e8fd41d0362a45fe07e1687ee071c4ffefc42365da65998e45"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_otbs_poa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3555509
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_otbs_poa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 193302
      sha256: "1c78c3c8b3060262675011620b91c1d084787155381a127283397ab9c8c58032"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbs_poa/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbs_poa/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbs_poa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.250526, -16.609294, -67.623637, -15.496734]
---

# OTBs POA SIM

Organizaciones Territoriales de Base para la Pogramacion de Operaciones Anuales.

## Ficha técnica

- **Capa original:** `sit:otbs_poa`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_otbs_poa`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_otbs_poa)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 728
- **Extensión WGS84:** `[-68.250526, -16.609294, -67.623637, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbs_poa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_otbs_poa) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_otbs_poa`).
[^metadata]: Metadatos de sit:otbs_poa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbs_poa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbs_poa/datapackage.json`).
