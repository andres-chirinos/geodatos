---
type: "Dataset"
title: "vuln-hidr"
description: "Capa vectorial pres-amen:vuln-hidr de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_pres_amen_vuln_hidr"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_pres_amen_vuln_hidr)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_vuln_hidr/metadata.json"
    title: "Metadatos de pres-amen:vuln-hidr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_vuln_hidr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vuln-hidr"
    alt_label:
      - "pres-amen:vuln-hidr"
      - "geodatosbolivia_raisg_ama_pres_amen_vuln_hidr"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_pres_amen_vuln_hidr/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6324531
      sha256: "872331eb1604a3fd6c7330e8356dd7ff32d37a52a2fdac000ca834606e7ed845"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_pres_amen_vuln_hidr/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 41140838
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_pres_amen_vuln_hidr/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2642959
      sha256: "4fb9b5d55cb6035f2ad3b98377e8da2770b201a157cf273abfb61d16d3a5a8e5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_vuln_hidr/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_vuln_hidr/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_vuln_hidr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.616303, -20.53515, -43.942364, 9.83094]
---

# vuln-hidr

Capa vectorial pres-amen:vuln-hidr de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pres-amen:vuln-hidr`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_pres_amen_vuln_hidr`](https://archive.org/details/geodatosbolivia_raisg_ama_pres_amen_vuln_hidr)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 1808
- **Extensión WGS84:** `[-79.616303, -20.53515, -43.942364, 9.83094]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_vuln_hidr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_pres_amen_vuln_hidr) (`https://archive.org/details/geodatosbolivia_raisg_ama_pres_amen_vuln_hidr`).
[^metadata]: Metadatos de pres-amen:vuln-hidr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_vuln_hidr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/pres_amen_vuln_hidr/datapackage.json`).
