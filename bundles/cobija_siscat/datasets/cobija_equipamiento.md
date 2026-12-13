---
type: "Dataset"
title: "equipamiento"
description: "Capa vectorial cobija:equipamiento de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_equipamiento"
    title: "Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_cobija_equipamiento)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_equipamiento/metadata.json"
    title: "Metadatos de cobija:equipamiento en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_equipamiento/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "equipamiento"
    alt_label:
      - "cobija:equipamiento"
      - "geodatosbolivia_cobija_siscat_cobija_equipamiento"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_equipamiento/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 58238
      sha256: "3e5394b35a5798b99e20188e552302eff242afd07ea823aed8db1a8c5c5d1a61"
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_equipamiento/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 175098
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_equipamiento/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45074
      sha256: "797a7701ac9fb0642cc9a62416676b9695ae390a2b29c6e70d76c6370991f22b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_equipamiento/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_equipamiento/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_equipamiento/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.8058, -11.128038, -68.752226, -11.003699]
---

# equipamiento

Capa vectorial cobija:equipamiento de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org.

## Ficha técnica

- **Capa original:** `cobija:equipamiento`[^metadata]
- **Fuente:** [Sistema de Catastro del Gobierno Autónomo Municipal de Cobija](../services/cobija_siscat.md)
- **Ítem Archive.org:** [`geodatosbolivia_cobija_siscat_cobija_equipamiento`](https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_equipamiento)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 209
- **Extensión WGS84:** `[-68.8058, -11.128038, -68.752226, -11.003699]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_equipamiento/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_cobija_equipamiento) (`https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_equipamiento`).
[^metadata]: Metadatos de cobija:equipamiento en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_equipamiento/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_equipamiento/datapackage.json`).
