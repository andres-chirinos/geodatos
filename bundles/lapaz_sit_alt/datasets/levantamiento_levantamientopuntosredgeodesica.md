---
type: "Dataset"
title: "Red Geodésica"
description: "Capa vectorial levantamiento:levantamientoPuntosRedGeodesica de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_levantamiento_levantamientopuntosredgeodesica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_levantamiento_levantamientopuntosredgeodesica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_levantamientopuntosredgeodesica/metadata.json"
    title: "Metadatos de levantamiento:levantamientoPuntosRedGeodesica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_levantamientopuntosredgeodesica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Geodésica"
    alt_label:
      - "levantamiento:levantamientoPuntosRedGeodesica"
      - "geodatosbolivia_lapaz_sit_alt_levantamiento_levantamientopuntosredgeodesica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_levantamiento_levantamientopuntosredgeodesica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32115
      sha256: "cf4cb4c1186433836cf6aa48ff3293f9c3ffb0f29752e81d12540b6259d199d5"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_levantamiento_levantamientopuntosredgeodesica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 187910
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_levantamiento_levantamientopuntosredgeodesica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38017
      sha256: "07b7f851926b3143b9b53fb1e2cfe9bfe3ddcd387331067b7332d08895b7f0ce"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_levantamientopuntosredgeodesica/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_levantamientopuntosredgeodesica/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_levantamientopuntosredgeodesica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169668, -16.601706, -68.028428, -16.431969]
---

# Red Geodésica

Capa vectorial levantamiento:levantamientoPuntosRedGeodesica de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `levantamiento:levantamientoPuntosRedGeodesica`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_levantamiento_levantamientopuntosredgeodesica`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_levantamiento_levantamientopuntosredgeodesica)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 365
- **Extensión WGS84:** `[-68.169668, -16.601706, -68.028428, -16.431969]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_levantamientopuntosredgeodesica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_levantamiento_levantamientopuntosredgeodesica) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_levantamiento_levantamientopuntosredgeodesica`).
[^metadata]: Metadatos de levantamiento:levantamientoPuntosRedGeodesica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_levantamientopuntosredgeodesica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_levantamientopuntosredgeodesica/datapackage.json`).
