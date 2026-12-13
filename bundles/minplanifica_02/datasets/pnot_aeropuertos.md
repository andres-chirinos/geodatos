---
type: "Dataset"
title: "aeropuertos"
description: "Capa vectorial pnot:aeropuertos de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "minplanifica"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_pnot_aeropuertos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_aeropuertos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_aeropuertos/metadata.json"
    title: "Metadatos de pnot:aeropuertos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_aeropuertos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "aeropuertos"
    alt_label:
      - "pnot:aeropuertos"
      - "geodatosbolivia_minplanifica_pnot_aeropuertos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_aeropuertos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7255
      sha256: "1c915ac1f6729230d9ce8eba9efd85901634192899aea5dc089a96603f8c2355"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_aeropuertos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15353
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_aeropuertos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21518
      sha256: "5293fe04ad2c540e20bfd13e53bc3df9b9549efb3dd364b82966c6598ec2597a"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/minplanifica.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_aeropuertos/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_aeropuertos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_aeropuertos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.088, -22.770942, -57.820453, -10.822363]
---

# aeropuertos

Capa vectorial pnot:aeropuertos de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pnot:aeropuertos`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_pnot_aeropuertos`](https://archive.org/details/geodatosbolivia_minplanifica_pnot_aeropuertos)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-69.088, -22.770942, -57.820453, -10.822363]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_aeropuertos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_aeropuertos) (`https://archive.org/details/geodatosbolivia_minplanifica_pnot_aeropuertos`).
[^metadata]: Metadatos de pnot:aeropuertos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_aeropuertos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_aeropuertos/datapackage.json`).
