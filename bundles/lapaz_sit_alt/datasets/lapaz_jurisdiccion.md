---
type: "Dataset"
title: "Jurisdiccion Municipio La Paz"
description: "Jurisdicción de acuerdo al PTDI y demanda municipal."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_jurisdiccion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_jurisdiccion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_jurisdiccion/metadata.json"
    title: "Metadatos de lapaz:jurisdiccion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_jurisdiccion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Jurisdiccion Municipio La Paz"
    alt_label:
      - "lapaz:jurisdiccion"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_jurisdiccion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_jurisdiccion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 34102
      sha256: "981a50ea7506d2029683ba3dbaee91060dd1d5a84e011ccfa93153c954898488"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_jurisdiccion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 76350
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_jurisdiccion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27698
      sha256: "9864edb1659bccd412044810de585b2b5e616b3f0dd04620004d6b3957ff3f70"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_jurisdiccion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_jurisdiccion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_jurisdiccion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.661835, -67.623439, -15.496734]
---

# Jurisdiccion Municipio La Paz

Jurisdicción de acuerdo al PTDI y demanda municipal.

## Ficha técnica

- **Capa original:** `lapaz:jurisdiccion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_jurisdiccion`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_jurisdiccion)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.261104, -16.661835, -67.623439, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_jurisdiccion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_jurisdiccion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_jurisdiccion`).
[^metadata]: Metadatos de lapaz:jurisdiccion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_jurisdiccion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_jurisdiccion/datapackage.json`).
