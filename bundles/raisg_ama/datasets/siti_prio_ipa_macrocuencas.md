---
type: "Dataset"
title: "Índice de Presiones y Amenazas por macrocuencas"
description: "Capa vectorial siti-prio:ipa_macrocuencas de RAISG - AMA archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "raisg_ama"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_siti_prio_ipa_macrocuencas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_siti_prio_ipa_macrocuencas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/siti_prio_ipa_macrocuencas/metadata.json"
    title: "Metadatos de siti-prio:ipa_macrocuencas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/siti_prio_ipa_macrocuencas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Índice de Presiones y Amenazas por macrocuencas"
    alt_label:
      - "siti-prio:ipa_macrocuencas"
      - "geodatosbolivia_raisg_ama_siti_prio_ipa_macrocuencas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_siti_prio_ipa_macrocuencas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1844969
      sha256: "5e0dcad92bb14a6a55d7bb3a91237874453e22b5c57a05e1c5d5a3dfb5621138"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_siti_prio_ipa_macrocuencas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6979957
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/siti_prio_ipa_macrocuencas/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/siti_prio_ipa_macrocuencas/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/siti_prio_ipa_macrocuencas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.6125, -20.479167, -43.595191, 10.059151]
---

# Índice de Presiones y Amenazas por macrocuencas

Capa vectorial siti-prio:ipa_macrocuencas de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `siti-prio:ipa_macrocuencas`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_siti_prio_ipa_macrocuencas`](https://archive.org/details/geodatosbolivia_raisg_ama_siti_prio_ipa_macrocuencas)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 86
- **Extensión WGS84:** `[-79.6125, -20.479167, -43.595191, 10.059151]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/siti_prio_ipa_macrocuencas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_siti_prio_ipa_macrocuencas) (`https://archive.org/details/geodatosbolivia_raisg_ama_siti_prio_ipa_macrocuencas`).
[^metadata]: Metadatos de siti-prio:ipa_macrocuencas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/siti_prio_ipa_macrocuencas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/siti_prio_ipa_macrocuencas/datapackage.json`).
