---
type: "Dataset"
title: "siti-rams"
description: "3. Sitios Ramsar"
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_regi_prot_siti_rams"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_regi_prot_siti_rams)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_siti_rams/metadata.json"
    title: "Metadatos de regi-prot:siti-rams en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_siti_rams/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "siti-rams"
    alt_label:
      - "regi-prot:siti-rams"
      - "geodatosbolivia_raisg_ama_regi_prot_siti_rams"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_regi_prot_siti_rams/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2755271
      sha256: "fe21e8b86045aa907eb5c64c40cb19ebb851a65a45da6a7fc75eb77d2e3e2218"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_regi_prot_siti_rams/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6839852
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_regi_prot_siti_rams/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 222402
      sha256: "aef34f42e9a18dec6e3c49bc68b0c22304813478d937a574126a62057cf88cc0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_siti_rams/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_siti_rams/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_siti_rams/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.44012, -20.035162, -43.403369, 5.981152]
---

# siti-rams

3. Sitios Ramsar

## Ficha técnica

- **Capa original:** `regi-prot:siti-rams`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_regi_prot_siti_rams`](https://archive.org/details/geodatosbolivia_raisg_ama_regi_prot_siti_rams)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 40
- **Extensión WGS84:** `[-79.44012, -20.035162, -43.403369, 5.981152]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_siti_rams/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_regi_prot_siti_rams) (`https://archive.org/details/geodatosbolivia_raisg_ama_regi_prot_siti_rams`).
[^metadata]: Metadatos de regi-prot:siti-rams en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_siti_rams/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/regi_prot_siti_rams/datapackage.json`).
