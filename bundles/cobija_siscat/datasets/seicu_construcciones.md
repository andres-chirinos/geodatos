---
type: "Dataset"
title: "CONSTRUCCIONES"
description: "Capa vectorial seicu:CONSTRUCCIONES de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_cobija_siscat_seicu_construcciones"
    title: "Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_seicu_construcciones)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_construcciones/metadata.json"
    title: "Metadatos de seicu:CONSTRUCCIONES en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_construcciones/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CONSTRUCCIONES"
    alt_label:
      - "seicu:CONSTRUCCIONES"
      - "geodatosbolivia_cobija_siscat_seicu_construcciones"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_seicu_construcciones/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2107137
      sha256: "9d0cc7ab1af7c1e48d3202d371b1601b2e86895ae99ccc75a6502aa994794a59"
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_seicu_construcciones/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8179542
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_seicu_construcciones/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1021138
      sha256: "ef2033aa3738d1aa1ff61be147ba2d13da2f699b98c788862ff672d8dd9f3482"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_construcciones/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_construcciones/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_construcciones/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.801246, -11.09027, -68.748447, -11.005083]
---

# CONSTRUCCIONES

Capa vectorial seicu:CONSTRUCCIONES de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org.

## Ficha técnica

- **Capa original:** `seicu:CONSTRUCCIONES`[^metadata]
- **Fuente:** [Sistema de Catastro del Gobierno Autónomo Municipal de Cobija](../services/cobija_siscat.md)
- **Ítem Archive.org:** [`geodatosbolivia_cobija_siscat_seicu_construcciones`](https://archive.org/details/geodatosbolivia_cobija_siscat_seicu_construcciones)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 18539
- **Extensión WGS84:** `[-68.801246, -11.09027, -68.748447, -11.005083]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_construcciones/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_seicu_construcciones) (`https://archive.org/details/geodatosbolivia_cobija_siscat_seicu_construcciones`).
[^metadata]: Metadatos de seicu:CONSTRUCCIONES en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_construcciones/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_construcciones/datapackage.json`).
