---
type: "Dataset"
title: "riesgo_amenaza"
description: "Capa vectorial lapaz:riesgo_amenaza de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_riesgo_amenaza"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_riesgo_amenaza)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgo_amenaza/metadata.json"
    title: "Metadatos de lapaz:riesgo_amenaza en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgo_amenaza/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "riesgo_amenaza"
    alt_label:
      - "lapaz:riesgo_amenaza"
      - "geodatosbolivia_lapaz_sit_lapaz_riesgo_amenaza"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_riesgo_amenaza/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 877936
      sha256: "f6a81795c88bec93eb934a953aea44ac9928c5ed0adbea577313d40dc1276630"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_riesgo_amenaza/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3171874
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_riesgo_amenaza/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 612672
      sha256: "21025c2d46af3c598718c548d79f606de82982e7a9352b0826e18fb3c5840d95"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgo_amenaza/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgo_amenaza/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgo_amenaza/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.168043, -16.604324, -68.025201, -16.432343]
---

# riesgo_amenaza

Capa vectorial lapaz:riesgo_amenaza de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:riesgo_amenaza`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_riesgo_amenaza`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_riesgo_amenaza)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.168043, -16.604324, -68.025201, -16.432343]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgo_amenaza/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_riesgo_amenaza) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_riesgo_amenaza`).
[^metadata]: Metadatos de lapaz:riesgo_amenaza en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgo_amenaza/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_riesgo_amenaza/datapackage.json`).
