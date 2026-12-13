---
type: "Dataset"
title: "Restitucion IGM 2006"
description: "Restitucion 2006, Catatrografía basem, IGM"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_restitucion_igm2006"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_restitucion_igm2006)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_restitucion_igm2006/metadata.json"
    title: "Metadatos de lapaz:restitucion_igm2006 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_restitucion_igm2006/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Restitucion IGM 2006"
    alt_label:
      - "lapaz:restitucion_igm2006"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_restitucion_igm2006"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_restitucion_igm2006/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7931256
      sha256: "aa7ebc2388b6a1c42889a723c64cb67386b300ab5543bd560a092bc5e9615f10"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_restitucion_igm2006/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49352220
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_restitucion_igm2006/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1494085
      sha256: "fffa5ecec65b5cb00f9c033b39fd3f13fd04a7aa572c30105295ea967eda74a3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_restitucion_igm2006/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_restitucion_igm2006/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_restitucion_igm2006/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170928, -16.518612, -68.125899, -16.487671]
---

# Restitucion IGM 2006

Restitucion 2006, Catatrografía basem, IGM

## Ficha técnica

- **Capa original:** `lapaz:restitucion_igm2006`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_restitucion_igm2006`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_restitucion_igm2006)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100000
- **Extensión WGS84:** `[-68.170928, -16.518612, -68.125899, -16.487671]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_restitucion_igm2006/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_restitucion_igm2006) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_restitucion_igm2006`).
[^metadata]: Metadatos de lapaz:restitucion_igm2006 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_restitucion_igm2006/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_restitucion_igm2006/datapackage.json`).
