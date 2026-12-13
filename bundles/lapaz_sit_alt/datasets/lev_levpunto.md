---
type: "Dataset"
title: "Levantamiento punto"
description: "Capa vectorial lev:levpunto de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_levpunto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_levpunto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levpunto/metadata.json"
    title: "Metadatos de lev:levpunto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levpunto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Levantamiento punto"
    alt_label:
      - "lev:levpunto"
      - "geodatosbolivia_lapaz_sit_alt_lev_levpunto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_levpunto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3542140
      sha256: "1ebebd3d27802a4f6d10c8aa9a91b9d88fc419fe4b10a7e727579900a3726c9a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_levpunto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28698375
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_levpunto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 614364
      sha256: "2102cb9a83ce12154588ded037150b7cd419adad7b18770de08eccaa13862280"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levpunto/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levpunto/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levpunto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.168433, -16.590887, -68.022708, -16.435754]
---

# Levantamiento punto

Capa vectorial lev:levpunto de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lev:levpunto`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lev_levpunto`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_levpunto)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100000
- **Extensión WGS84:** `[-68.168433, -16.590887, -68.022708, -16.435754]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levpunto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_levpunto) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_levpunto`).
[^metadata]: Metadatos de lev:levpunto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levpunto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levpunto/datapackage.json`).
