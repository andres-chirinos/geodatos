---
type: "Dataset"
title: "OTBs Rurales"
description: "Organizaciones Territorial de Base Rurales, elaborados por la SMPD-DPE."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_otbrural"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_otbrural)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbrural/metadata.json"
    title: "Metadatos de sit:otbrural en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbrural/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OTBs Rurales"
    alt_label:
      - "sit:otbrural"
      - "geodatosbolivia_lapaz_sit_alt_sit_otbrural"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_otbrural/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 266763
      sha256: "b5ec8e6b1576ef050710d54ace08b11168924e7ec5e748fa8310c5a1f5e9d630"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_otbrural/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 771351
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_otbrural/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 140828
      sha256: "acf5386f6cb6c911da9639113004508d2142ca32044f7e5ad243869d5d69ab33"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbrural/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbrural/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbrural/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.250526, -16.56181, -67.623637, -15.496617]
---

# OTBs Rurales

Organizaciones Territorial de Base Rurales, elaborados por la SMPD-DPE.

## Ficha técnica

- **Capa original:** `sit:otbrural`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_otbrural`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_otbrural)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 87
- **Extensión WGS84:** `[-68.250526, -16.56181, -67.623637, -15.496617]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbrural/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_otbrural) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_otbrural`).
[^metadata]: Metadatos de sit:otbrural en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbrural/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbrural/datapackage.json`).
