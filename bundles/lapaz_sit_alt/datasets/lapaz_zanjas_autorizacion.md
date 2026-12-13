---
type: "Dataset"
title: "_geo_autorizacion"
description: "Capa vectorial lapaz:zanjas_autorizacion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_zanjas_autorizacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_zanjas_autorizacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zanjas_autorizacion/metadata.json"
    title: "Metadatos de lapaz:zanjas_autorizacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zanjas_autorizacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "_geo_autorizacion"
    alt_label:
      - "lapaz:zanjas_autorizacion"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_zanjas_autorizacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_zanjas_autorizacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5496385
      sha256: "263ec4843cc52ceca01bb40b16fb22a5b3226cc7ca14b837b3b2e5a88775f962"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_zanjas_autorizacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 66634769
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_zanjas_autorizacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 210350
      sha256: "9b7cf64f9c5fae68f0c37f8a6dc86e63cdfaf8884ae1104f3d3d16a6fb50d8df"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zanjas_autorizacion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zanjas_autorizacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zanjas_autorizacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.964847, -16.938551, -67.398368, -10.421181]
---

# _geo_autorizacion

Capa vectorial lapaz:zanjas_autorizacion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:zanjas_autorizacion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_zanjas_autorizacion`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_zanjas_autorizacion)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 32960
- **Extensión WGS84:** `[-71.964847, -16.938551, -67.398368, -10.421181]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zanjas_autorizacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_zanjas_autorizacion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_zanjas_autorizacion`).
[^metadata]: Metadatos de lapaz:zanjas_autorizacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zanjas_autorizacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_zanjas_autorizacion/datapackage.json`).
