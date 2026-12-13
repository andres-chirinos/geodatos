---
type: "Dataset"
title: "Predios Municipales por Uso"
description: "Capa vectorial lapaz:poligonos_ubi2 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_poligonos_ubi2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_poligonos_ubi2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_poligonos_ubi2/metadata.json"
    title: "Metadatos de lapaz:poligonos_ubi2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_poligonos_ubi2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Predios Municipales por Uso"
    alt_label:
      - "lapaz:poligonos_ubi2"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_poligonos_ubi2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_poligonos_ubi2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6174684
      sha256: "f9f42908d8c8d8cc9fdd5018469f541d9316ccf0d4c9a358c6367681350ee951"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_poligonos_ubi2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22655110
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_poligonos_ubi2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 672716
      sha256: "66342f38c50f50d440e909d8bd70e296295add12e84d55ea79902ee312a4a427"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_poligonos_ubi2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_poligonos_ubi2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_poligonos_ubi2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170934, -16.600872, -67.656207, -15.667501]
---

# Predios Municipales por Uso

Capa vectorial lapaz:poligonos_ubi2 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:poligonos_ubi2`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_poligonos_ubi2`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_poligonos_ubi2)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 8367
- **Extensión WGS84:** `[-68.170934, -16.600872, -67.656207, -15.667501]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_poligonos_ubi2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_poligonos_ubi2) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_poligonos_ubi2`).
[^metadata]: Metadatos de lapaz:poligonos_ubi2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_poligonos_ubi2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_poligonos_ubi2/datapackage.json`).
