---
type: "Dataset"
title: "Bicicleteada"
description: "Capa vectorial sit:bicicleteada de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_bicicleteada"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_bicicleteada)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_bicicleteada/metadata.json"
    title: "Metadatos de sit:bicicleteada en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_bicicleteada/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Bicicleteada"
    alt_label:
      - "sit:bicicleteada"
      - "geodatosbolivia_lapaz_sit_alt_sit_bicicleteada"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_bicicleteada/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4202
      sha256: "ad21f357a0bf0358e32834d7ffc7aecddd8fab7d636be178e086be62c92e691c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_bicicleteada/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4834
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_bicicleteada/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18051
      sha256: "e61e653ed1728393e7da3541780b673fbc00127b3fe58570311fb0d1d0928845"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_bicicleteada/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_bicicleteada/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_bicicleteada/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.144146, -16.54173, -68.077898, -16.490931]
---

# Bicicleteada

Capa vectorial sit:bicicleteada de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:bicicleteada`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_bicicleteada`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_bicicleteada)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.144146, -16.54173, -68.077898, -16.490931]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_bicicleteada/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_bicicleteada) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_bicicleteada`).
[^metadata]: Metadatos de sit:bicicleteada en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_bicicleteada/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_bicicleteada/datapackage.json`).
