---
type: "Dataset"
title: "lim_cuencas"
description: "Capa vectorial Limite_Referenciales:lim_cuencas de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_limite_referenciales_lim_cuencas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_limite_referenciales_lim_cuencas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_cuencas/metadata.json"
    title: "Metadatos de Limite_Referenciales:lim_cuencas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_cuencas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "lim_cuencas"
    alt_label:
      - "Limite_Referenciales:lim_cuencas"
      - "geodatosbolivia_raisg_ama_limite_referenciales_lim_cuencas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_limite_referenciales_lim_cuencas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 35396744
      sha256: "1c2058b9086d8fd0b6d04a79e2cb52b2c9d2376a1a1385b2bf04640ce9e0e084"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_limite_referenciales_lim_cuencas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 116273765
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_limite_referenciales_lim_cuencas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6741489
      sha256: "48f827433a14161480268d487f4ef401fb6834be318dff81089f45891280475c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_cuencas/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_cuencas/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_cuencas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.617211, -33.750969, -28.840489, 10.36125]
---

# lim_cuencas

Capa vectorial Limite_Referenciales:lim_cuencas de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Limite_Referenciales:lim_cuencas`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_limite_referenciales_lim_cuencas`](https://archive.org/details/geodatosbolivia_raisg_ama_limite_referenciales_lim_cuencas)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 502
- **Extensión WGS84:** `[-79.617211, -33.750969, -28.840489, 10.36125]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_cuencas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_limite_referenciales_lim_cuencas) (`https://archive.org/details/geodatosbolivia_raisg_ama_limite_referenciales_lim_cuencas`).
[^metadata]: Metadatos de Limite_Referenciales:lim_cuencas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_cuencas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/limite_referenciales_lim_cuencas/datapackage.json`).
