---
type: "Dataset"
title: "Infraestructura Artistico Cultural"
description: "Mapa Cultural, infraestructura Artistico y Cultural, SMPD"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_infrartisticacultural"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_culturas_infrartisticacultural)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_infrartisticacultural/metadata.json"
    title: "Metadatos de culturas:infrArtisticaCultural en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_infrartisticacultural/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Infraestructura Artistico Cultural"
    alt_label:
      - "culturas:infrArtisticaCultural"
      - "geodatosbolivia_lapaz_sit_alt_culturas_infrartisticacultural"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_infrartisticacultural/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 61505
      sha256: "6de58f1c199451b3d27256ffdb0911d848fc66c51e5c13a7fc84e4cd8a7b8cb8"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_infrartisticacultural/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 273036
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_infrartisticacultural/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26629
      sha256: "61c2f136f3cb08d2e3ad2bc6a58054308a606b1ea09fd46b0f58e433cf158300"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_infrartisticacultural/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_infrartisticacultural/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_infrartisticacultural/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.16717, -16.565263, -68.049452, -16.471343]
---

# Infraestructura Artistico Cultural

Mapa Cultural, infraestructura Artistico y Cultural, SMPD

## Ficha técnica

- **Capa original:** `culturas:infrArtisticaCultural`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_culturas_infrartisticacultural`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_infrartisticacultural)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 172
- **Extensión WGS84:** `[-68.16717, -16.565263, -68.049452, -16.471343]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_infrartisticacultural/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_culturas_infrartisticacultural) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_infrartisticacultural`).
[^metadata]: Metadatos de culturas:infrArtisticaCultural en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_infrartisticacultural/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_infrartisticacultural/datapackage.json`).
