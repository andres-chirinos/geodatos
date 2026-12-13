---
type: "Dataset"
title: "Predios en Riesgo"
description: "Capa vectorial lapaz:prediosRiesgo de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_prediosriesgo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_prediosriesgo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_prediosriesgo/metadata.json"
    title: "Metadatos de lapaz:prediosRiesgo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_prediosriesgo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Predios en Riesgo"
    alt_label:
      - "lapaz:prediosRiesgo"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_prediosriesgo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_prediosriesgo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 714159
      sha256: "1c65c77ca6ace0da909663da6bf9554d9426809ef779edf9211a19e1b396822d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_prediosriesgo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3108102
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_prediosriesgo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 174253
      sha256: "8902cd6fab4d31cd1bb5bbf58ab5abe7b269593cb8dc243d4f704b432cdafa70"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_prediosriesgo/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_prediosriesgo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_prediosriesgo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.161422, -16.599272, -68.038802, -16.46781]
---

# Predios en Riesgo

Capa vectorial lapaz:prediosRiesgo de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:prediosRiesgo`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_prediosriesgo`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_prediosriesgo)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 4336
- **Extensión WGS84:** `[-68.161422, -16.599272, -68.038802, -16.46781]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_prediosriesgo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_prediosriesgo) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_prediosriesgo`).
[^metadata]: Metadatos de lapaz:prediosRiesgo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_prediosriesgo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_prediosriesgo/datapackage.json`).
