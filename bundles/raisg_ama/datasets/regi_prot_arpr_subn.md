---
type: "Dataset"
title: "arpr-subn"
description: "2. Áreas Protegidas subnacionales"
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_regi_prot_arpr_subn"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_regi_prot_arpr_subn)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_arpr_subn/metadata.json"
    title: "Metadatos de regi-prot:arpr-subn en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_arpr_subn/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "arpr-subn"
    alt_label:
      - "regi-prot:arpr-subn"
      - "geodatosbolivia_raisg_ama_regi_prot_arpr_subn"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_regi_prot_arpr_subn/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9492155
      sha256: "18989ec1369739294058cf92189939fdd96f81c74dba33057dc2994f75791834"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_regi_prot_arpr_subn/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24101602
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_regi_prot_arpr_subn/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 862243
      sha256: "f17e1ad1f5e240d5d78eaa8133453a5517e80a7bd02c7e03498e163da8f568a3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_arpr_subn/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_arpr_subn/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_arpr_subn/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.308576, -20.53515, -43.399318, 4.513407]
---

# arpr-subn

2. Áreas Protegidas subnacionales

## Ficha técnica

- **Capa original:** `regi-prot:arpr-subn`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_regi_prot_arpr_subn`](https://archive.org/details/geodatosbolivia_raisg_ama_regi_prot_arpr_subn)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 468
- **Extensión WGS84:** `[-79.308576, -20.53515, -43.399318, 4.513407]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_arpr_subn/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_regi_prot_arpr_subn) (`https://archive.org/details/geodatosbolivia_raisg_ama_regi_prot_arpr_subn`).
[^metadata]: Metadatos de regi-prot:arpr-subn en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_arpr_subn/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_arpr_subn/datapackage.json`).
