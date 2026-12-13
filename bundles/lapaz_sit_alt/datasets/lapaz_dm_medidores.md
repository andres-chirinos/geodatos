---
type: "Dataset"
title: "Medidores Direccion de Mantenimiento"
description: "Capa vectorial lapaz:dm_medidores de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_dm_medidores"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_dm_medidores)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_medidores/metadata.json"
    title: "Metadatos de lapaz:dm_medidores en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_medidores/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Medidores Direccion de Mantenimiento"
    alt_label:
      - "lapaz:dm_medidores"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_dm_medidores"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_dm_medidores/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6744
      sha256: "637d3463e7bd6872a65286634361f7d100c17cfb84d65531f3c0d8491d2a61fb"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_dm_medidores/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25808
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_dm_medidores/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21698
      sha256: "2dec1a2b2e85b89db91572621877c39797623bda8d5f435dcc6e646f0958fea9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_medidores/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_medidores/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_medidores/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.151345, -16.549204, -68.059205, -16.479031]
---

# Medidores Direccion de Mantenimiento

Capa vectorial lapaz:dm_medidores de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:dm_medidores`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_dm_medidores`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_dm_medidores)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 114
- **Extensión WGS84:** `[-68.151345, -16.549204, -68.059205, -16.479031]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_medidores/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_dm_medidores) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_dm_medidores`).
[^metadata]: Metadatos de lapaz:dm_medidores en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_medidores/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dm_medidores/datapackage.json`).
