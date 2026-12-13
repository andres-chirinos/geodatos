---
type: "Dataset"
title: "Mora ATM Centro"
description: "Publicacion para encuesta"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_mora_atm_centro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_geosit_mora_atm_centro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_mora_atm_centro/metadata.json"
    title: "Metadatos de geosit:mora_atm_centro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_mora_atm_centro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mora ATM Centro"
    alt_label:
      - "geosit:mora_atm_centro"
      - "geodatosbolivia_lapaz_sit_alt_geosit_mora_atm_centro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_mora_atm_centro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 403523
      sha256: "10be93a13fad8e0b0e39edcce64d0335832d6b6ed9eee992bc129be1438b95d0"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_mora_atm_centro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3962052
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_geosit_mora_atm_centro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 151731
      sha256: "312af11ef54d3b60ae9da93ab81a41a2374e9394adf618c353fff5de30b08d9d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_mora_atm_centro/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_mora_atm_centro/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_mora_atm_centro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.14421, -16.51563, -68.115416, -16.483168]
---

# Mora ATM Centro

Publicacion para encuesta

## Ficha técnica

- **Capa original:** `geosit:mora_atm_centro`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_geosit_mora_atm_centro`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_mora_atm_centro)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3853
- **Extensión WGS84:** `[-68.14421, -16.51563, -68.115416, -16.483168]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_mora_atm_centro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_geosit_mora_atm_centro) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_geosit_mora_atm_centro`).
[^metadata]: Metadatos de geosit:mora_atm_centro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_mora_atm_centro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/geosit_mora_atm_centro/datapackage.json`).
