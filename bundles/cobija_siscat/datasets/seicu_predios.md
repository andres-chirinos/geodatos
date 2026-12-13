---
type: "Dataset"
title: "PREDIOS"
description: "Capa vectorial seicu:PREDIOS de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_cobija_siscat_seicu_predios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_seicu_predios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_predios/metadata.json"
    title: "Metadatos de seicu:PREDIOS en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_predios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PREDIOS"
    alt_label:
      - "seicu:PREDIOS"
      - "geodatosbolivia_cobija_siscat_seicu_predios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_seicu_predios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1870057
      sha256: "e1b8a6af64a2e568c2d44b902b4d10f79d9c09561e01150d745c6b33086d136f"
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_seicu_predios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8140012
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_seicu_predios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1098801
      sha256: "f2c402e077ab0c2211a6a4639a8afb8c29ca7077f9c51213d053a8a4c36fa93b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_predios/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_predios/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_predios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.802045, -11.090436, -68.748195, -11.004864]
---

# PREDIOS

Capa vectorial seicu:PREDIOS de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org.

## Ficha técnica

- **Capa original:** `seicu:PREDIOS`[^metadata]
- **Fuente:** [Sistema de Catastro del Gobierno Autónomo Municipal de Cobija](../services/cobija_siscat.md)
- **Ítem Archive.org:** [`geodatosbolivia_cobija_siscat_seicu_predios`](https://archive.org/details/geodatosbolivia_cobija_siscat_seicu_predios)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 13679
- **Extensión WGS84:** `[-68.802045, -11.090436, -68.748195, -11.004864]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_predios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_seicu_predios) (`https://archive.org/details/geodatosbolivia_cobija_siscat_seicu_predios`).
[^metadata]: Metadatos de seicu:PREDIOS en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_predios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_predios/datapackage.json`).
