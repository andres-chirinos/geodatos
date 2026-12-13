---
type: "Dataset"
title: "MANZANOS"
description: "Capa vectorial seicu:MANZANOS de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_cobija_siscat_seicu_manzanos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_seicu_manzanos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_manzanos/metadata.json"
    title: "Metadatos de seicu:MANZANOS en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_manzanos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "MANZANOS"
    alt_label:
      - "seicu:MANZANOS"
      - "geodatosbolivia_cobija_siscat_seicu_manzanos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_seicu_manzanos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 592455
      sha256: "c278e5f425087bc8ac0dd0016b7998df91c659b29e02537a9526fe5811e0e4af"
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_seicu_manzanos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1579122
    - ref: "https://archive.org/download/geodatosbolivia_cobija_siscat_seicu_manzanos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 165730
      sha256: "f4cd75920e956589a123ee833f8c6ea2cae17877d21306dc8fef5b1c9cd8d4fb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_manzanos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_manzanos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Catastro del Gobierno Autónomo Municipal de Cobija"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_manzanos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.801772, -11.090455, -68.748266, -11.004882]
---

# MANZANOS

Capa vectorial seicu:MANZANOS de Sistema de Catastro del Gobierno Autónomo Municipal de Cobija archivada en Archive.org.

## Ficha técnica

- **Capa original:** `seicu:MANZANOS`[^metadata]
- **Fuente:** [Sistema de Catastro del Gobierno Autónomo Municipal de Cobija](../services/cobija_siscat.md)
- **Ítem Archive.org:** [`geodatosbolivia_cobija_siscat_seicu_manzanos`](https://archive.org/details/geodatosbolivia_cobija_siscat_seicu_manzanos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1085
- **Extensión WGS84:** `[-68.801772, -11.090455, -68.748266, -11.004882]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_manzanos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_cobija_siscat_seicu_manzanos) (`https://archive.org/details/geodatosbolivia_cobija_siscat_seicu_manzanos`).
[^metadata]: Metadatos de seicu:MANZANOS en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_manzanos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/cobija_siscat/seicu_manzanos/datapackage.json`).
