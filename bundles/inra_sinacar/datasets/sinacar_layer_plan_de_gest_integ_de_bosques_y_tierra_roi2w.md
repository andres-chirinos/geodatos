---
type: "Dataset"
title: "layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w"
description: "Capa vectorial sinacar:layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "inra_sinacar"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w"
    title: "Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w/metadata.json"
    title: "Metadatos de sinacar:layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w"
    alt_label:
      - "sinacar:layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w"
      - "geodatosbolivia_inra_sinacar_sinacar_layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1450123
      sha256: "d458bef3fa583ccbe8cfeab7c278635e2636df25354213c3daf11603ca2fc0f6"
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3169067
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 85843
      sha256: "d94cfa1303a4319357e4b477f666c58ce7d6906412941accf771b414cdd7ab7a"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/inra_sinacar.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.35486, -22.16486, -59.38269, -10.496354]
---

# layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w

Capa vectorial sinacar:layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sinacar:layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w`[^metadata]
- **Fuente:** [Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)](../services/inra_sinacar.md)
- **Ítem Archive.org:** [`geodatosbolivia_inra_sinacar_sinacar_layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w`](https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 93
- **Extensión WGS84:** `[-69.35486, -22.16486, -59.38269, -10.496354]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w) (`https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w`).
[^metadata]: Metadatos de sinacar:layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_de_gest_integ_de_bosques_y_tierra_roi2w/datapackage.json`).
