---
type: "Dataset"
title: "Predios Unidad de Bienes Inmuebles"
description: "Capa vectorial ubi:ubiprediopunto de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubiprediopunto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_ubiprediopunto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiprediopunto/metadata.json"
    title: "Metadatos de ubi:ubiprediopunto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiprediopunto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Predios Unidad de Bienes Inmuebles"
    alt_label:
      - "ubi:ubiprediopunto"
      - "geodatosbolivia_lapaz_sit_alt_ubi_ubiprediopunto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubiprediopunto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 118464
      sha256: "48c0835aaa30612cfda297d8048aeffea2ceed4a28bebe721ac12c5902854ad1"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubiprediopunto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1005444
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubiprediopunto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 77428
      sha256: "07386347739faea2d24760b83131dc6044f3f1786e30e27807aa23065b25f2bf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiprediopunto/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiprediopunto/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiprediopunto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170009, -16.579466, -67.669003, -15.766794]
---

# Predios Unidad de Bienes Inmuebles

Capa vectorial ubi:ubiprediopunto de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ubi:ubiprediopunto`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_ubi_ubiprediopunto`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubiprediopunto)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1893
- **Extensión WGS84:** `[-68.170009, -16.579466, -67.669003, -15.766794]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiprediopunto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_ubiprediopunto) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubiprediopunto`).
[^metadata]: Metadatos de ubi:ubiprediopunto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiprediopunto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubiprediopunto/datapackage.json`).
