---
type: "Dataset"
title: "Macrodistritos Municipales 2019"
description: "Capa vectorial lapaz:macrodistritos_2019 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_macrodistritos_2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_macrodistritos_2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_macrodistritos_2019/metadata.json"
    title: "Metadatos de lapaz:macrodistritos_2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_macrodistritos_2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Macrodistritos Municipales 2019"
    alt_label:
      - "lapaz:macrodistritos_2019"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_macrodistritos_2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_macrodistritos_2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 119408
      sha256: "3fdbbc222be1ca5688e9ecffaea7510e706ce50f95d19181f0ba1d1500e6ba77"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_macrodistritos_2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 441354
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_macrodistritos_2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45464
      sha256: "fbbe03b077fa19361b3dacdc2a0d3ab6ec8a8597322dff1b7ad9197adf278cbd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_macrodistritos_2019/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_macrodistritos_2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_macrodistritos_2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.608977, -67.623439, -15.496734]
---

# Macrodistritos Municipales 2019

Capa vectorial lapaz:macrodistritos_2019 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:macrodistritos_2019`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_macrodistritos_2019`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_macrodistritos_2019)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-68.261104, -16.608977, -67.623439, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_macrodistritos_2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_macrodistritos_2019) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_macrodistritos_2019`).
[^metadata]: Metadatos de lapaz:macrodistritos_2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_macrodistritos_2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_macrodistritos_2019/datapackage.json`).
