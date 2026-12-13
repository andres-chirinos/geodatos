---
type: "Dataset"
title: "construcciones"
description: "Capa vectorial cobija:construcciones de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_construcciones"
    title: "Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_cobija_construcciones)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_construcciones/metadata.json"
    title: "Metadatos de cobija:construcciones en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_construcciones/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "construcciones"
    alt_label:
      - "cobija:construcciones"
      - "geodatosbolivia_cobija_siscat_cobija_construcciones"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_construcciones/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4327509
      sha256: "7d8df3fa7afde43b14b22b32c65f379a60f88c5afe9a84b6ee4a03f3ba1213f7"
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_construcciones/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18137861
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_construcciones/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1580220
      sha256: "4f40ae90eb981505359ac08891a18a098cd0a9daa55d826c72a10f61e18434ae"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_construcciones/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_construcciones/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_construcciones/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.809394, -11.151992, -68.748513, -11.000797]
---

# construcciones

Capa vectorial cobija:construcciones de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org.

## Ficha técnica

- **Capa original:** `cobija:construcciones`[^metadata]
- **Fuente:** [Sistema de Catastro del Gobierno Autónomo Municipal de Cobija](../services/cobija_siscat.md)
- **Ítem Archive.org:** [`geodatosbolivia_cobija_siscat_cobija_construcciones`](https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_construcciones)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 39572
- **Extensión WGS84:** `[-68.809394, -11.151992, -68.748513, -11.000797]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_construcciones/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_cobija_construcciones) (`https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_construcciones`).
[^metadata]: Metadatos de cobija:construcciones en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_construcciones/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_construcciones/datapackage.json`).
