---
type: "Dataset"
title: "Festividades"
description: "Mapa cultural, manifestacion festivas, SMC"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_festividades2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_culturas_festividades2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_festividades2/metadata.json"
    title: "Metadatos de culturas:festividades2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_festividades2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Festividades"
    alt_label:
      - "culturas:festividades2"
      - "geodatosbolivia_lapaz_sit_alt_culturas_festividades2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_festividades2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 78638
      sha256: "61abf8463769a84f7b2280fb19dea4104ca6b8d1f18cbb416461f3f48e252589"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_festividades2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 405830
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_festividades2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44477
      sha256: "2adb5dd1843c63ad7eacbfc21c8cf196de4bf50ee186c5c138bc0dc8b4459498"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_festividades2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_festividades2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_festividades2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167735, -16.577139, -67.979639, -16.049557]
---

# Festividades

Mapa cultural, manifestacion festivas, SMC

## Ficha técnica

- **Capa original:** `culturas:festividades2`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_culturas_festividades2`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_festividades2)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 248
- **Extensión WGS84:** `[-68.167735, -16.577139, -67.979639, -16.049557]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_festividades2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_culturas_festividades2) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_festividades2`).
[^metadata]: Metadatos de culturas:festividades2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_festividades2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_festividades2/datapackage.json`).
