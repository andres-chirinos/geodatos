---
type: "Dataset"
title: "terri-indi"
description: "1. Territorios Indígenas"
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_regi_prot_terri_indi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_regi_prot_terri_indi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_terri_indi/metadata.json"
    title: "Metadatos de regi-prot:terri-indi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_terri_indi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "terri-indi"
    alt_label:
      - "regi-prot:terri-indi"
      - "geodatosbolivia_raisg_ama_regi_prot_terri_indi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_regi_prot_terri_indi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 54198152
      sha256: "aea7920d766b13e39706a039192d9e703e178eef4851793daf50daaed2d02c80"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_regi_prot_terri_indi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 158555252
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_regi_prot_terri_indi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 8378038
      sha256: "5a2fa902d8962df550d2c06ac84a854a7ed26a4556c8fc8b8c1b38991877b7b9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_terri_indi/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_terri_indi/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_terri_indi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.571728, -20.522035, -44.724072, 10.059151]
---

# terri-indi

1. Territorios Indígenas

## Ficha técnica

- **Capa original:** `regi-prot:terri-indi`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_regi_prot_terri_indi`](https://archive.org/details/geodatosbolivia_raisg_ama_regi_prot_terri_indi)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 7171
- **Extensión WGS84:** `[-79.571728, -20.522035, -44.724072, 10.059151]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_terri_indi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_regi_prot_terri_indi) (`https://archive.org/details/geodatosbolivia_raisg_ama_regi_prot_terri_indi`).
[^metadata]: Metadatos de regi-prot:terri-indi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_terri_indi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_terri_indi/datapackage.json`).
