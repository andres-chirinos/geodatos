---
type: "Dataset"
title: "credito bisa puntos"
description: "Capa vectorial lapaz:creditobisa_puntos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_creditobisa_puntos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_creditobisa_puntos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_creditobisa_puntos/metadata.json"
    title: "Metadatos de lapaz:creditobisa_puntos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_creditobisa_puntos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "credito bisa puntos"
    alt_label:
      - "lapaz:creditobisa_puntos"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_creditobisa_puntos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_creditobisa_puntos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22226
      sha256: "a3f124fc1f8752aa89a53164ec597b98aab510ab70d9c0d097395ed4a0515e00"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_creditobisa_puntos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 166332
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_creditobisa_puntos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31503
      sha256: "4b6d7e3d22178730f40a7be0b581a1d466e2696d90b3b97c3a091b039a8d12f7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_creditobisa_puntos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_creditobisa_puntos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_creditobisa_puntos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.166836, -16.570511, -67.667795, -15.673001]
---

# credito bisa puntos

Capa vectorial lapaz:creditobisa_puntos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:creditobisa_puntos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_creditobisa_puntos`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_creditobisa_puntos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 228
- **Extensión WGS84:** `[-68.166836, -16.570511, -67.667795, -15.673001]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_creditobisa_puntos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_creditobisa_puntos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_creditobisa_puntos`).
[^metadata]: Metadatos de lapaz:creditobisa_puntos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_creditobisa_puntos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_creditobisa_puntos/datapackage.json`).
