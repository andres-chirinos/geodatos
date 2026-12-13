---
type: "Dataset"
title: "layer_proceso_saneamiento_2022_b3lf6"
description: "Capa vectorial externo:proceso_saneamiento_2022 de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "inra_sinacar"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_inra_sinacar_externo_proceso_saneamiento_2022"
    title: "Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_externo_proceso_saneamiento_2022)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/externo_proceso_saneamiento_2022/metadata.json"
    title: "Metadatos de externo:proceso_saneamiento_2022 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/externo_proceso_saneamiento_2022/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_proceso_saneamiento_2022_b3lf6"
    alt_label:
      - "externo:proceso_saneamiento_2022"
      - "geodatosbolivia_inra_sinacar_externo_proceso_saneamiento_2022"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_externo_proceso_saneamiento_2022/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5996187
      sha256: "e5df17af1c3805e3fff624c20208601e45a4abcb5082864cbd164d432dcfdfe3"
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_externo_proceso_saneamiento_2022/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19889683
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_externo_proceso_saneamiento_2022/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1186898
      sha256: "0be0b025ac91845aa95cf95e3e4610d1b4c4321a8720c8b633da94b030839a18"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/inra_sinacar.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/externo_proceso_saneamiento_2022/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/externo_proceso_saneamiento_2022/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/externo_proceso_saneamiento_2022/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# layer_proceso_saneamiento_2022_b3lf6

Capa vectorial externo:proceso_saneamiento_2022 de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `externo:proceso_saneamiento_2022`[^metadata]
- **Fuente:** [Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)](../services/inra_sinacar.md)
- **Ítem Archive.org:** [`geodatosbolivia_inra_sinacar_externo_proceso_saneamiento_2022`](https://archive.org/details/geodatosbolivia_inra_sinacar_externo_proceso_saneamiento_2022)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/externo_proceso_saneamiento_2022/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_externo_proceso_saneamiento_2022) (`https://archive.org/details/geodatosbolivia_inra_sinacar_externo_proceso_saneamiento_2022`).
[^metadata]: Metadatos de externo:proceso_saneamiento_2022 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/externo_proceso_saneamiento_2022/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/externo_proceso_saneamiento_2022/datapackage.json`).
