---
type: "Dataset"
title: "hapalopsittacamelanotis"
description: "Capa vectorial geonode:hapalopsittacamelanotis de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hapalopsittacamelanotis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hapalopsittacamelanotis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hapalopsittacamelanotis/metadata.json"
    title: "Metadatos de geonode:hapalopsittacamelanotis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hapalopsittacamelanotis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "hapalopsittacamelanotis"
    alt_label:
      - "geonode:hapalopsittacamelanotis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_hapalopsittacamelanotis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hapalopsittacamelanotis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32649
      sha256: "f0412575cac7a7bb22f2130d4a6e681dfa4b302a8484ffd78e1cc21f8403ad03"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hapalopsittacamelanotis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 821842
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_hapalopsittacamelanotis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51632
      sha256: "3b801a7596ae58cc6a6173bce65fbfdd0db553ffa6c1fc6c8fb8d9031fe1bc36"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hapalopsittacamelanotis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hapalopsittacamelanotis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hapalopsittacamelanotis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-76.433328, -18.041664, -63.783327, -9.191664]
---

# hapalopsittacamelanotis

Capa vectorial geonode:hapalopsittacamelanotis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:hapalopsittacamelanotis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_hapalopsittacamelanotis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hapalopsittacamelanotis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 668
- **Extensión WGS84:** `[-76.433328, -18.041664, -63.783327, -9.191664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hapalopsittacamelanotis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_hapalopsittacamelanotis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_hapalopsittacamelanotis`).
[^metadata]: Metadatos de geonode:hapalopsittacamelanotis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hapalopsittacamelanotis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_hapalopsittacamelanotis/datapackage.json`).
