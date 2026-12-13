---
type: "Dataset"
title: "Areas de Forestación y Alta Pendiente"
description: "Caracterización de áreas de forestación en base Planimetrias."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_dgaforestacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_dgaforestacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dgaforestacion/metadata.json"
    title: "Metadatos de lapaz:dgaforestacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dgaforestacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Areas de Forestación y Alta Pendiente"
    alt_label:
      - "lapaz:dgaforestacion"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_dgaforestacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_dgaforestacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 179416
      sha256: "df3d62d853a830ae70e1bdfcffe5564caca977380c5fb7053e514c732d6a94ae"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_dgaforestacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 689885
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_dgaforestacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63071
      sha256: "4d831d833ddf7a01fa37d7739485409fcd29fbb27fdeff858450d8f2857c034b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dgaforestacion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dgaforestacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dgaforestacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167714, -16.551518, -68.033142, -16.436438]
---

# Areas de Forestación y Alta Pendiente

Caracterización de áreas de forestación en base Planimetrias.

## Ficha técnica

- **Capa original:** `lapaz:dgaforestacion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_dgaforestacion`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_dgaforestacion)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 312
- **Extensión WGS84:** `[-68.167714, -16.551518, -68.033142, -16.436438]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dgaforestacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_dgaforestacion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_dgaforestacion`).
[^metadata]: Metadatos de lapaz:dgaforestacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dgaforestacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_dgaforestacion/datapackage.json`).
