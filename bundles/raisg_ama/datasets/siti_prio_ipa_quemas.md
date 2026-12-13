---
type: "Dataset"
title: "Índice de presión por quemas e incendios"
description: "Capa vectorial siti-prio:ipa_quemas de RAISG - AMA archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "raisg_ama"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_siti_prio_ipa_quemas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_siti_prio_ipa_quemas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/siti_prio_ipa_quemas/metadata.json"
    title: "Metadatos de siti-prio:ipa_quemas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/siti_prio_ipa_quemas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Índice de presión por quemas e incendios"
    alt_label:
      - "siti-prio:ipa_quemas"
      - "geodatosbolivia_raisg_ama_siti_prio_ipa_quemas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_siti_prio_ipa_quemas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11843622
      sha256: "055745e06c6f2101f5d7398178d8d977f10ce0a156c180610a79099cef144e4a"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_siti_prio_ipa_quemas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 48698216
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/siti_prio_ipa_quemas/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/siti_prio_ipa_quemas/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/siti_prio_ipa_quemas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.571331, -20.53515, -43.746117, 9.833334]
---

# Índice de presión por quemas e incendios

Capa vectorial siti-prio:ipa_quemas de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `siti-prio:ipa_quemas`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_siti_prio_ipa_quemas`](https://archive.org/details/geodatosbolivia_raisg_ama_siti_prio_ipa_quemas)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10984
- **Extensión WGS84:** `[-79.571331, -20.53515, -43.746117, 9.833334]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/siti_prio_ipa_quemas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_siti_prio_ipa_quemas) (`https://archive.org/details/geodatosbolivia_raisg_ama_siti_prio_ipa_quemas`).
[^metadata]: Metadatos de siti-prio:ipa_quemas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/siti_prio_ipa_quemas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/siti_prio_ipa_quemas/datapackage.json`).
