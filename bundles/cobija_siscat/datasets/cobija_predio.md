---
type: "Dataset"
title: "predio"
description: "Capa vectorial cobija:predio de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_predio"
    title: "Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_cobija_predio)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_predio/metadata.json"
    title: "Metadatos de cobija:predio en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_predio/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "predio"
    alt_label:
      - "cobija:predio"
      - "geodatosbolivia_cobija_siscat_cobija_predio"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_predio/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2716090
      sha256: "97686784257299aa6bce778873bd3f4977f6f3e4bcb5ce059233b0bd91e3f491"
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_predio/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14048033
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_predio/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1272223
      sha256: "74dc6187cef3c6e9f1dedb17e5912feb405a240b24ed39a34de63c4c690db777"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_predio/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_predio/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_predio/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.809648, -11.171122, -68.748255, -10.998598]
---

# predio

Capa vectorial cobija:predio de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org.

## Ficha técnica

- **Capa original:** `cobija:predio`[^metadata]
- **Fuente:** [Sistema de Catastro del Gobierno Autónomo Municipal de Cobija](../services/cobija_siscat.md)
- **Ítem Archive.org:** [`geodatosbolivia_cobija_siscat_cobija_predio`](https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_predio)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 32977
- **Extensión WGS84:** `[-68.809648, -11.171122, -68.748255, -10.998598]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_predio/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_cobija_predio) (`https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_predio`).
[^metadata]: Metadatos de cobija:predio en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_predio/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_predio/datapackage.json`).
