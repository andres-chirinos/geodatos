---
type: "Dataset"
title: "Macrodistritos Municipales"
description: "Macrodistritos actualizado según O.M. 198/2013. Fuente: OMPD-DOT."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_macrodistritos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_macrodistritos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_macrodistritos/metadata.json"
    title: "Metadatos de lapaz:macrodistritos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_macrodistritos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Macrodistritos Municipales"
    alt_label:
      - "lapaz:macrodistritos"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_macrodistritos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_macrodistritos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 77847
      sha256: "1b724e3d7ee17803ace5b34646a591a298c5cece8ac7e5a2c6c88fb4699bcca4"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_macrodistritos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 275769
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_macrodistritos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42086
      sha256: "0f4bb8d3bfed5e61f2c10d18655c6056519d1291a20459e27df352562962cb31"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_macrodistritos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_macrodistritos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_macrodistritos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261256, -16.608977, -67.623581, -15.496617]
---

# Macrodistritos Municipales

Macrodistritos actualizado según O.M. 198/2013. Fuente: OMPD-DOT.

## Ficha técnica

- **Capa original:** `lapaz:macrodistritos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_macrodistritos`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_macrodistritos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.261256, -16.608977, -67.623581, -15.496617]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_macrodistritos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_macrodistritos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_macrodistritos`).
[^metadata]: Metadatos de lapaz:macrodistritos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_macrodistritos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_macrodistritos/datapackage.json`).
