---
type: "Dataset"
title: "indigenous_territory"
description: "Capa vectorial layer:indigenous_territory de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_layer_indigenous_territory"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_layer_indigenous_territory)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_indigenous_territory/metadata.json"
    title: "Metadatos de layer:indigenous_territory en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_indigenous_territory/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "indigenous_territory"
    alt_label:
      - "layer:indigenous_territory"
      - "geodatosbolivia_raisg_ama_layer_indigenous_territory"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_indigenous_territory/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16868718
      sha256: "d47c57d263eb2fa87a75fe928be074e0fab065e1f9cb58e5f532d71ed89f07ab"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_indigenous_territory/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44543936
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_indigenous_territory/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3869013
      sha256: "3876f76d35ff687537d2dc565fc701d3dfb67df5e591768105f771cb1ecb0164"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_indigenous_territory/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_indigenous_territory/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_indigenous_territory/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.561958, -20.522035, -44.911434, 10.059151]
---

# indigenous_territory

Capa vectorial layer:indigenous_territory de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `layer:indigenous_territory`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_layer_indigenous_territory`](https://archive.org/details/geodatosbolivia_raisg_ama_layer_indigenous_territory)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6969
- **Extensión WGS84:** `[-79.561958, -20.522035, -44.911434, 10.059151]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_indigenous_territory/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_layer_indigenous_territory) (`https://archive.org/details/geodatosbolivia_raisg_ama_layer_indigenous_territory`).
[^metadata]: Metadatos de layer:indigenous_territory en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_indigenous_territory/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_indigenous_territory/datapackage.json`).
