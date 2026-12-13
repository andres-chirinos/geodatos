---
type: "Dataset"
title: "mine-lega"
description: "Capa vectorial pres-amen:mine-lega de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_pres_amen_mine_lega"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_pres_amen_mine_lega)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_mine_lega/metadata.json"
    title: "Metadatos de pres-amen:mine-lega en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_mine_lega/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mine-lega"
    alt_label:
      - "pres-amen:mine-lega"
      - "geodatosbolivia_raisg_ama_pres_amen_mine_lega"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_pres_amen_mine_lega/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 30527222
      sha256: "05004db172c83764a2612676091bcbb01cb2815ccd1fe669f02704576025ed72"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_pres_amen_mine_lega/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 153017086
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_pres_amen_mine_lega/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 10126981
      sha256: "8e8ff8ce0365ea043ef269478312a5e7013113d9f931deb2f8221be7e84f75ce"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_mine_lega/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_mine_lega/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_mine_lega/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.617211, -20.534128, -43.639573, 8.692472]
---

# mine-lega

Capa vectorial pres-amen:mine-lega de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pres-amen:mine-lega`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_pres_amen_mine_lega`](https://archive.org/details/geodatosbolivia_raisg_ama_pres_amen_mine_lega)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 96490
- **Extensión WGS84:** `[-79.617211, -20.534128, -43.639573, 8.692472]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_mine_lega/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_pres_amen_mine_lega) (`https://archive.org/details/geodatosbolivia_raisg_ama_pres_amen_mine_lega`).
[^metadata]: Metadatos de pres-amen:mine-lega en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_mine_lega/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_mine_lega/datapackage.json`).
