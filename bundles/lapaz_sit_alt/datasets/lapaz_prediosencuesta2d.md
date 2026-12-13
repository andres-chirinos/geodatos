---
type: "Dataset"
title: "prediosEncuesta2D"
description: "Capa vectorial lapaz:prediosEncuesta2D de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_prediosencuesta2d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_prediosencuesta2d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_prediosencuesta2d/metadata.json"
    title: "Metadatos de lapaz:prediosEncuesta2D en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_prediosencuesta2d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "prediosEncuesta2D"
    alt_label:
      - "lapaz:prediosEncuesta2D"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_prediosencuesta2d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_prediosencuesta2d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 247354
      sha256: "5158b8e0eec9847e660808369b6c2febd151a5ca14b911a3629f2a220545b708"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_prediosencuesta2d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1051269
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_prediosencuesta2d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 75477
      sha256: "d55cdd31e7599ebfc6258cb83741fe9a79d79a7068c2ba7c38b9e17249e17d61"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_prediosencuesta2d/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_prediosencuesta2d/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_prediosencuesta2d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.130916, -16.506697, -68.093739, -16.497438]
---

# prediosEncuesta2D

Capa vectorial lapaz:prediosEncuesta2D de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:prediosEncuesta2D`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_prediosencuesta2d`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_prediosencuesta2d)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1209
- **Extensión WGS84:** `[-68.130916, -16.506697, -68.093739, -16.497438]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_prediosencuesta2d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_prediosencuesta2d) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_prediosencuesta2d`).
[^metadata]: Metadatos de lapaz:prediosEncuesta2D en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_prediosencuesta2d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_prediosencuesta2d/datapackage.json`).
