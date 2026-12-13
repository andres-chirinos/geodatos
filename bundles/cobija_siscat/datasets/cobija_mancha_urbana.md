---
type: "Dataset"
title: "mancha_urbana"
description: "Capa vectorial cobija:mancha_urbana de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_mancha_urbana"
    title: "Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_cobija_mancha_urbana)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_mancha_urbana/metadata.json"
    title: "Metadatos de cobija:mancha_urbana en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_mancha_urbana/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mancha_urbana"
    alt_label:
      - "cobija:mancha_urbana"
      - "geodatosbolivia_cobija_siscat_cobija_mancha_urbana"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_mancha_urbana/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10710
      sha256: "8d07fb2cd9a6c7cb2fa54a5ef34384f52cfef02b64c4cb52ae25724aec15777d"
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_mancha_urbana/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19723
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_cobija_mancha_urbana/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23873
      sha256: "711d9660fd4abd67d437ef8fb45f138887f17932a09191ab9d419e9b9a765635"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_mancha_urbana/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_mancha_urbana/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_mancha_urbana/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.809757, -11.14941, -68.7478, -10.997399]
---

# mancha_urbana

Capa vectorial cobija:mancha_urbana de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org.

## Ficha técnica

- **Capa original:** `cobija:mancha_urbana`[^metadata]
- **Fuente:** [Sistema de Catastro del Gobierno Autónomo Municipal de Cobija](../services/cobija_siscat.md)
- **Ítem Archive.org:** [`geodatosbolivia_cobija_siscat_cobija_mancha_urbana`](https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_mancha_urbana)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.809757, -11.14941, -68.7478, -10.997399]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_mancha_urbana/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_cobija_mancha_urbana) (`https://archive.org/details/geodatosbolivia_cobija_siscat_cobija_mancha_urbana`).
[^metadata]: Metadatos de cobija:mancha_urbana en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_mancha_urbana/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/cobija_mancha_urbana/datapackage.json`).
