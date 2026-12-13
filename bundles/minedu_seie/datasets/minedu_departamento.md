---
type: "Dataset"
title: "departamento"
description: "Capa vectorial minedu:departamento de Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minedu_seie_minedu_departamento"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minedu_seie_minedu_departamento)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_departamento/metadata.json"
    title: "Metadatos de minedu:departamento en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_departamento/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "departamento"
    alt_label:
      - "minedu:departamento"
      - "geodatosbolivia_minedu_seie_minedu_departamento"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minedu_seie_minedu_departamento/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2140301
      sha256: "85570a67df74800ed03a23d6c9c4161cb9937296727e700b8f3b77c651c6c89e"
    - ref: "https://archive.org/download/geodatosbolivia_minedu_seie_minedu_departamento/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6718739
    - ref: "https://archive.org/download/geodatosbolivia_minedu_seie_minedu_departamento/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 205872
      sha256: "0db569cf57bf96710502f286953d911491485173f5373e88c462590caf5f5e1e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_departamento/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_departamento/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_departamento/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645294, -22.906873, -57.458426, -9.669633]
---

# departamento

Capa vectorial minedu:departamento de Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `minedu:departamento`[^metadata]
- **Fuente:** [Sistema de Estadísticas e Indicadores Educativos (SEIE) del Ministerio de Educación](../services/minedu_seie.md)
- **Ítem Archive.org:** [`geodatosbolivia_minedu_seie_minedu_departamento`](https://archive.org/details/geodatosbolivia_minedu_seie_minedu_departamento)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:3857`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645294, -22.906873, -57.458426, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_departamento/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minedu_seie_minedu_departamento) (`https://archive.org/details/geodatosbolivia_minedu_seie_minedu_departamento`).
[^metadata]: Metadatos de minedu:departamento en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_departamento/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minedu_seie/minedu_departamento/datapackage.json`).
