---
type: "Dataset"
title: "municipality"
description: "Capa vectorial layer:municipality de RAISG - AMA archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_raisg_ama_layer_municipality"
    title: "Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_layer_municipality)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_municipality/metadata.json"
    title: "Metadatos de layer:municipality en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_municipality/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-10-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "municipality"
    alt_label:
      - "layer:municipality"
      - "geodatosbolivia_raisg_ama_layer_municipality"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_municipality/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20057765
      sha256: "8d79633e21e856ef473af4bab05f0fa2623539c3590020133ddd229f8cedd26c"
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_municipality/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 70049817
    - ref: "https://archive.org/download/geodatosbolivia_raisg_ama_layer_municipality/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4147277
      sha256: "975f30c97a4f6681e54482d715e35a3ca1db8300fab62938beff66536708828e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_municipality/collection.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_municipality/datapackage.json"
      format: "application/json"
      publisher:
        name: "RAISG - AMA"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_municipality/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.617211, -20.53515, -43.399318, 10.059151]
---

# municipality

Capa vectorial layer:municipality de RAISG - AMA archivada en Archive.org.

## Ficha técnica

- **Capa original:** `layer:municipality`[^metadata]
- **Fuente:** [RAISG - AMA](../services/raisg_ama.md)
- **Ítem Archive.org:** [`geodatosbolivia_raisg_ama_layer_municipality`](https://archive.org/details/geodatosbolivia_raisg_ama_layer_municipality)[^archive]
- **Fecha de archivado:** `2026-10-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2410
- **Extensión WGS84:** `[-79.617211, -20.53515, -43.399318, 10.059151]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_municipality/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_raisg_ama_layer_municipality) (`https://archive.org/details/geodatosbolivia_raisg_ama_layer_municipality`).
[^metadata]: Metadatos de layer:municipality en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_municipality/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/raisg_ama/layer_municipality/datapackage.json`).
