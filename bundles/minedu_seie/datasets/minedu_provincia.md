---
type: "Dataset"
title: "provincia"
description: "Capa vectorial minedu:provincia de Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "minedu_seie"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_minedu_seie_minedu_provincia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minedu_seie_minedu_provincia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_provincia/metadata.json"
    title: "Metadatos de minedu:provincia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_provincia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "provincia"
    alt_label:
      - "minedu:provincia"
      - "geodatosbolivia_minedu_seie_minedu_provincia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minedu_seie_minedu_provincia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4084369
      sha256: "7bbcd95665343892f36dd68dab6519be0aed82f02f6f7a017d9c49825ed0a102"
    - ref: "https://archive.org/download/geodatosbolivia_minedu_seie_minedu_provincia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15178670
    - ref: "https://archive.org/download/geodatosbolivia_minedu_seie_minedu_provincia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 728540
      sha256: "dcc1a2352bbcd0ac06ed51e10c6ab3034ea070437ac167dc4b71a7893e1a946d"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/minedu_seie.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_provincia/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_provincia/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_provincia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645294, -22.906873, -57.458426, -9.669633]
---

# provincia

Capa vectorial minedu:provincia de Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `minedu:provincia`[^metadata]
- **Fuente:** [Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación](../services/minedu_seie.md)
- **Ítem Archive.org:** [`geodatosbolivia_minedu_seie_minedu_provincia`](https://archive.org/details/geodatosbolivia_minedu_seie_minedu_provincia)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:3857`
- **Número de entidades:** 112
- **Extensión WGS84:** `[-69.645294, -22.906873, -57.458426, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_provincia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minedu_seie_minedu_provincia) (`https://archive.org/details/geodatosbolivia_minedu_seie_minedu_provincia`).
[^metadata]: Metadatos de minedu:provincia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_provincia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_provincia/datapackage.json`).
