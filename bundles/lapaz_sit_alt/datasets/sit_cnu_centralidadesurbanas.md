---
type: "Dataset"
title: "Centralidades Urbanas"
description: "Centralidades Urbanas, SMP"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_cnu_centralidadesurbanas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_cnu_centralidadesurbanas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_centralidadesurbanas/metadata.json"
    title: "Metadatos de sit:cnu_centralidadesurbanas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_centralidadesurbanas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centralidades Urbanas"
    alt_label:
      - "sit:cnu_centralidadesurbanas"
      - "geodatosbolivia_lapaz_sit_alt_sit_cnu_centralidadesurbanas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_cnu_centralidadesurbanas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 56799
      sha256: "b2e4199729a6e07adf9f6e181c643dffb019bbf08b674942a36307ead43cf1a6"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_cnu_centralidadesurbanas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 160084
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_cnu_centralidadesurbanas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35022
      sha256: "48b3647cd57c3c3ddf3f61f852f72ce83e1b3e234179a823a1f16216ce64e831"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_centralidadesurbanas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_centralidadesurbanas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_centralidadesurbanas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.16879, -16.589249, -68.043507, -16.468244]
---

# Centralidades Urbanas

Centralidades Urbanas, SMP

## Ficha técnica

- **Capa original:** `sit:cnu_centralidadesurbanas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_cnu_centralidadesurbanas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_cnu_centralidadesurbanas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-68.16879, -16.589249, -68.043507, -16.468244]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_centralidadesurbanas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_cnu_centralidadesurbanas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_cnu_centralidadesurbanas`).
[^metadata]: Metadatos de sit:cnu_centralidadesurbanas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_centralidadesurbanas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_cnu_centralidadesurbanas/datapackage.json`).
