---
type: "Dataset"
title: "layer_ecorregiones_1_xawjk"
description: "Capa vectorial infocapa:layer_ecorregiones_1_xawjk de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "minplanifica"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_ecorregiones_1_xawjk"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_ecorregiones_1_xawjk)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ecorregiones_1_xawjk/metadata.json"
    title: "Metadatos de infocapa:layer_ecorregiones_1_xawjk en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ecorregiones_1_xawjk/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_ecorregiones_1_xawjk"
    alt_label:
      - "infocapa:layer_ecorregiones_1_xawjk"
      - "geodatosbolivia_minplanifica_infocapa_layer_ecorregiones_1_xawjk"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_ecorregiones_1_xawjk/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7846107
      sha256: "412e3786a5bc3d7c8b8f5c9d93ed2d6a11fa95ed11ccf399ba3591b261057803"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_ecorregiones_1_xawjk/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27467478
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_ecorregiones_1_xawjk/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2129476
      sha256: "672d8559237f30bdc67619ba34ee52a7ebf75c57863246ab84cbf519fee7ffd9"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/minplanifica.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ecorregiones_1_xawjk/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ecorregiones_1_xawjk/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ecorregiones_1_xawjk/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.651537, -22.905781, -57.454202, -9.656503]
---

# layer_ecorregiones_1_xawjk

Capa vectorial infocapa:layer_ecorregiones_1_xawjk de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_ecorregiones_1_xawjk`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_ecorregiones_1_xawjk`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_ecorregiones_1_xawjk)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 676
- **Extensión WGS84:** `[-69.651537, -22.905781, -57.454202, -9.656503]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ecorregiones_1_xawjk/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_ecorregiones_1_xawjk) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_ecorregiones_1_xawjk`).
[^metadata]: Metadatos de infocapa:layer_ecorregiones_1_xawjk en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ecorregiones_1_xawjk/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ecorregiones_1_xawjk/datapackage.json`).
