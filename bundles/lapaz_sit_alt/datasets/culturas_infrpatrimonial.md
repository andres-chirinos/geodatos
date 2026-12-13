---
type: "Dataset"
title: "Edificaciones y Monumentos Patrimoniales"
description: "Mapa Cultural, Edificacion y monumentos patrimoniales, SMC"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_infrpatrimonial"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_culturas_infrpatrimonial)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_infrpatrimonial/metadata.json"
    title: "Metadatos de culturas:infrPatrimonial en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_infrpatrimonial/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Edificaciones y Monumentos Patrimoniales"
    alt_label:
      - "culturas:infrPatrimonial"
      - "geodatosbolivia_lapaz_sit_alt_culturas_infrpatrimonial"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_infrpatrimonial/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 33627
      sha256: "4bd5a148fa4dff56186e8afab70780ce9dc2af223c4f17127e900ad8e8de3753"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_infrpatrimonial/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 110696
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_infrpatrimonial/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22680
      sha256: "db907626e2856ab22bbc0808500b098c5ffadc10f7612f071de6a972dea00d89"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_infrpatrimonial/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_infrpatrimonial/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_infrpatrimonial/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.15152, -16.572535, -68.066899, -16.469003]
---

# Edificaciones y Monumentos Patrimoniales

Mapa Cultural, Edificacion y monumentos patrimoniales, SMC

## Ficha técnica

- **Capa original:** `culturas:infrPatrimonial`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_culturas_infrpatrimonial`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_infrpatrimonial)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 87
- **Extensión WGS84:** `[-68.15152, -16.572535, -68.066899, -16.469003]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_infrpatrimonial/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_culturas_infrpatrimonial) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_infrpatrimonial`).
[^metadata]: Metadatos de culturas:infrPatrimonial en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_infrpatrimonial/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_infrpatrimonial/datapackage.json`).
