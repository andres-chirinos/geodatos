---
type: "Dataset"
title: "lim_biogeografico"
description: "Capa vectorial Limite_Referenciales:lim_biogeografico de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_limite_referenciales_lim_biogeografico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_limite_referenciales_lim_biogeografico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_biogeografico/metadata.json"
    title: "Metadatos de Limite_Referenciales:lim_biogeografico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_biogeografico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "lim_biogeografico"
    alt_label:
      - "Limite_Referenciales:lim_biogeografico"
      - "geodatosbolivia_raisg_ama_limite_referenciales_lim_biogeografico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_limite_referenciales_lim_biogeografico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2824174
      sha256: "2400f81bd7f2f2fb8a163cb50c3a100c594f683aaf3d2f1604dfcba2f0428538"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_limite_referenciales_lim_biogeografico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6479448
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_limite_referenciales_lim_biogeografico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 215820
      sha256: "f087002519f9451ee7244ba39230a662fc065c947c51b402f0060e0052e40fa3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_biogeografico/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_biogeografico/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_biogeografico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.501988, -18.162473, -43.399318, 10.059151]
---

# lim_biogeografico

Capa vectorial Limite_Referenciales:lim_biogeografico de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Limite_Referenciales:lim_biogeografico`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_limite_referenciales_lim_biogeografico`](https://archive.org/details/geodatosbolivia_raisg_ama_limite_referenciales_lim_biogeografico)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-79.501988, -18.162473, -43.399318, 10.059151]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_biogeografico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_limite_referenciales_lim_biogeografico) (`https://archive.org/details/geodatosbolivia_raisg_ama_limite_referenciales_lim_biogeografico`).
[^metadata]: Metadatos de Limite_Referenciales:lim_biogeografico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_biogeografico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_biogeografico/datapackage.json`).
