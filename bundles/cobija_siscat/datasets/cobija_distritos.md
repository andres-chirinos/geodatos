---
type: "Dataset"
title: "distritos"
description: "Capa vectorial cobija:distritos de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_distritos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_cobija_distritos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_distritos/metadata.json"
    title: "Metadatos de cobija:distritos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_distritos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "distritos"
    alt_label:
      - "cobija:distritos"
      - "geodatosbolivia_cobija_siscat_cobija_distritos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_distritos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21051
      sha256: "5c56f81fdf1e0aeb540991de6d12cd14240dc2723d3ad28eee292afa00967e64"
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_distritos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 60737
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_distritos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34011
      sha256: "fc920d23a88adb5a8edc35002d256b69abe70207e1fadf777913fe9168c6ad60"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_distritos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_distritos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_distritos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.809757, -11.14941, -68.7478, -10.997399]
---

# distritos

Capa vectorial cobija:distritos de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org.

## Ficha técnica

- **Capa original:** `cobija:distritos`[^metadata]
- **Fuente:** [Sistema de Catastro del Gobierno Autónomo Municipal de Cobija](../services/cobija_siscat.md)
- **Ítem Archive.org:** [`geodatosbolivia_cobija_siscat_cobija_distritos`](https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_distritos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-68.809757, -11.14941, -68.7478, -10.997399]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_distritos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_cobija_distritos) (`https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_distritos`).
[^metadata]: Metadatos de cobija:distritos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_distritos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_distritos/datapackage.json`).
