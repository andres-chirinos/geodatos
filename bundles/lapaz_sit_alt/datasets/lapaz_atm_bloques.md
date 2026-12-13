---
type: "Dataset"
title: "Bloques Los Pinos"
description: "Capa vectorial lapaz:atm_bloques de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_atm_bloques"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_atm_bloques)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_atm_bloques/metadata.json"
    title: "Metadatos de lapaz:atm_bloques en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_atm_bloques/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Bloques Los Pinos"
    alt_label:
      - "lapaz:atm_bloques"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_atm_bloques"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_atm_bloques/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 45745
      sha256: "fa8a444d37e49b8ada85a2a4a90d26837ea26f1c043d0fcf7396d317e4377308"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_atm_bloques/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 167279
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_atm_bloques/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26449
      sha256: "4b8d3bd3b5bf0229fbb09b89b8df46d5af0c25c9258d85313e8ef14f4b450b41"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_atm_bloques/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_atm_bloques/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_atm_bloques/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.076432, -16.545335, -68.070639, -16.54248]
---

# Bloques Los Pinos

Capa vectorial lapaz:atm_bloques de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:atm_bloques`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_atm_bloques`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_atm_bloques)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 161
- **Extensión WGS84:** `[-68.076432, -16.545335, -68.070639, -16.54248]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_atm_bloques/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_atm_bloques) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_atm_bloques`).
[^metadata]: Metadatos de lapaz:atm_bloques en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_atm_bloques/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_atm_bloques/datapackage.json`).
