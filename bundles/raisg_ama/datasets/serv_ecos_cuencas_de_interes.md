---
type: "Dataset"
title: "Cuencas_de_interes"
description: "Capa vectorial serv-ecos:Cuencas_de_interes de RAISG - AMA archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "raisg_ama"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_serv_ecos_cuencas_de_interes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_serv_ecos_cuencas_de_interes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_cuencas_de_interes/metadata.json"
    title: "Metadatos de serv-ecos:Cuencas_de_interes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_cuencas_de_interes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuencas_de_interes"
    alt_label:
      - "serv-ecos:Cuencas_de_interes"
      - "geodatosbolivia_raisg_ama_serv_ecos_cuencas_de_interes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_serv_ecos_cuencas_de_interes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3404622
      sha256: "5b32fc70344f616292c625c5daaa725cbe4f6ec8241a4d86b7298834f8f3065e"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_serv_ecos_cuencas_de_interes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13247448
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_serv_ecos_cuencas_de_interes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 544869
      sha256: "7149d2257a6661648346088a729405ba035a1d46d6a9b859d02acdfbf3c7d9de"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/raisg_ama.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_cuencas_de_interes/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_cuencas_de_interes/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_cuencas_de_interes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.6125, -20.479167, -43.595191, 10.059151]
---

# Cuencas_de_interes

Capa vectorial serv-ecos:Cuencas_de_interes de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `serv-ecos:Cuencas_de_interes`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_serv_ecos_cuencas_de_interes`](https://archive.org/details/geodatosbolivia_raisg_ama_serv_ecos_cuencas_de_interes)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 82
- **Extensión WGS84:** `[-79.6125, -20.479167, -43.595191, 10.059151]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_cuencas_de_interes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_serv_ecos_cuencas_de_interes) (`https://archive.org/details/geodatosbolivia_raisg_ama_serv_ecos_cuencas_de_interes`).
[^metadata]: Metadatos de serv-ecos:Cuencas_de_interes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_cuencas_de_interes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/serv_ecos_cuencas_de_interes/datapackage.json`).
