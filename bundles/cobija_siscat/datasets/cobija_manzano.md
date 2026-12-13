---
type: "Dataset"
title: "manzano"
description: "Capa vectorial cobija:manzano de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "cobija_siscat"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_manzano"
    title: "Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_cobija_manzano)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_manzano/metadata.json"
    title: "Metadatos de cobija:manzano en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_manzano/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "manzano"
    alt_label:
      - "cobija:manzano"
      - "geodatosbolivia_cobija_siscat_cobija_manzano"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_manzano/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 766635
      sha256: "d268fc759472379e042a9c9c6d81b3e44e5531edc4d9645bb5d83d5cb9c0f847"
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_manzano/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2010367
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_manzano/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 284294
      sha256: "5e9dc9c35811ed7d33cab0ece6596a2a15ce12eec94ea4272b31198f8be6afbb"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/cobija_siscat.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_manzano/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_manzano/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_manzano/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.807805, -11.148326, -68.748255, -10.998933]
---

# manzano

Capa vectorial cobija:manzano de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org.

## Ficha técnica

- **Capa original:** `cobija:manzano`[^metadata]
- **Fuente:** [Sistema de Catastro del Gobierno Autónomo Municipal de Cobija](../services/cobija_siscat.md)
- **Ítem Archive.org:** [`geodatosbolivia_cobija_siscat_cobija_manzano`](https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_manzano)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2673
- **Extensión WGS84:** `[-68.807805, -11.148326, -68.748255, -10.998933]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_manzano/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_cobija_manzano) (`https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_manzano`).
[^metadata]: Metadatos de cobija:manzano en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_manzano/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_manzano/datapackage.json`).
