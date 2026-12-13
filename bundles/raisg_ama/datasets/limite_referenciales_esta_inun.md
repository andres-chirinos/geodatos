---
type: "Dataset"
title: "esta-inun"
description: "Capa vectorial Limite_Referenciales:esta-inun de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_limite_referenciales_esta_inun"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_limite_referenciales_esta_inun)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_esta_inun/metadata.json"
    title: "Metadatos de Limite_Referenciales:esta-inun en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_esta_inun/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "esta-inun"
    alt_label:
      - "Limite_Referenciales:esta-inun"
      - "geodatosbolivia_raisg_ama_limite_referenciales_esta_inun"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_limite_referenciales_esta_inun/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9805172
      sha256: "7cd6b22002dd300e1420dd38b3cfd9b7474f12d3e67aa6c79bd024ff3291ae12"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_limite_referenciales_esta_inun/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 72000852
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_limite_referenciales_esta_inun/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4555388
      sha256: "8d0da344e6b61eab67e9b74ba9a7d70795f3352ab993c213267069336114a39d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_esta_inun/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_esta_inun/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_esta_inun/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.617211, -20.53515, -43.399318, 10.059151]
---

# esta-inun

Capa vectorial Limite_Referenciales:esta-inun de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Limite_Referenciales:esta-inun`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_limite_referenciales_esta_inun`](https://archive.org/details/geodatosbolivia_raisg_ama_limite_referenciales_esta_inun)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 7182
- **Extensión WGS84:** `[-79.617211, -20.53515, -43.399318, 10.059151]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_esta_inun/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_limite_referenciales_esta_inun) (`https://archive.org/details/geodatosbolivia_raisg_ama_limite_referenciales_esta_inun`).
[^metadata]: Metadatos de Limite_Referenciales:esta-inun en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_esta_inun/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_esta_inun/datapackage.json`).
