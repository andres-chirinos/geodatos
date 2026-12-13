---
type: "Dataset"
title: "Espacios al aire libre"
description: "Mapa cultural, Espacios al aíre libre con proyección cultural, SMC"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_espacioslibres"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_culturas_espacioslibres)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_espacioslibres/metadata.json"
    title: "Metadatos de culturas:espaciosLibres en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_espacioslibres/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Espacios al aire libre"
    alt_label:
      - "culturas:espaciosLibres"
      - "geodatosbolivia_lapaz_sit_alt_culturas_espacioslibres"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_espacioslibres/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16526
      sha256: "1f8b582499a81589e3fa48769bd4c81783c2618543357a67c445af72bb1a5a84"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_espacioslibres/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47000
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_culturas_espacioslibres/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25519
      sha256: "cb0fbe273f84a4e458011d2f359b4bc5e4740025bc1c9b858d31cda6e4dd94e9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_espacioslibres/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_espacioslibres/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_espacioslibres/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.138907, -16.573993, -68.022772, -16.477576]
---

# Espacios al aire libre

Mapa cultural, Espacios al aíre libre con proyección cultural, SMC

## Ficha técnica

- **Capa original:** `culturas:espaciosLibres`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_culturas_espacioslibres`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_espacioslibres)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 49
- **Extensión WGS84:** `[-68.138907, -16.573993, -68.022772, -16.477576]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_espacioslibres/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_culturas_espacioslibres) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_culturas_espacioslibres`).
[^metadata]: Metadatos de culturas:espaciosLibres en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_espacioslibres/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/culturas_espacioslibres/datapackage.json`).
