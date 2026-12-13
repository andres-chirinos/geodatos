---
type: "Dataset"
title: "vwCatastroGesProTramite"
description: "Capa vectorial levantamiento:vwCatastroGesProTramite de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_levantamiento_vwcatastrogesprotramite"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_levantamiento_vwcatastrogesprotramite)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_vwcatastrogesprotramite/metadata.json"
    title: "Metadatos de levantamiento:vwCatastroGesProTramite en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_vwcatastrogesprotramite/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vwCatastroGesProTramite"
    alt_label:
      - "levantamiento:vwCatastroGesProTramite"
      - "geodatosbolivia_lapaz_sit_alt_levantamiento_vwcatastrogesprotramite"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_levantamiento_vwcatastrogesprotramite/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2166563
      sha256: "9d2faed7ba841e213cb7a8e118f764674c99f342380f7bf840667bc14ce21da7"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_levantamiento_vwcatastrogesprotramite/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25836065
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_levantamiento_vwcatastrogesprotramite/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 511895
      sha256: "71cac76463aa1203827e3c0ae0538fe9941b0facfe2469056dda08424c941d48"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_vwcatastrogesprotramite/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_vwcatastrogesprotramite/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_vwcatastrogesprotramite/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170855, -16.600288, -68.011836, -16.429044]
---

# vwCatastroGesProTramite

Capa vectorial levantamiento:vwCatastroGesProTramite de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `levantamiento:vwCatastroGesProTramite`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_levantamiento_vwcatastrogesprotramite`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_levantamiento_vwcatastrogesprotramite)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 28260
- **Extensión WGS84:** `[-68.170855, -16.600288, -68.011836, -16.429044]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_vwcatastrogesprotramite/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_levantamiento_vwcatastrogesprotramite) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_levantamiento_vwcatastrogesprotramite`).
[^metadata]: Metadatos de levantamiento:vwCatastroGesProTramite en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_vwcatastrogesprotramite/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/levantamiento_vwcatastrogesprotramite/datapackage.json`).
