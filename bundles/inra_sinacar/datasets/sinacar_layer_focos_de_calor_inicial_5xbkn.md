---
type: "Dataset"
title: "layer_focos_de_calor_inicial_5xbkn"
description: "Capa vectorial sinacar:layer_focos_de_calor_inicial_5xbkn de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_focos_de_calor_inicial_5xbkn"
    title: "Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_focos_de_calor_inicial_5xbkn)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_focos_de_calor_inicial_5xbkn/metadata.json"
    title: "Metadatos de sinacar:layer_focos_de_calor_inicial_5xbkn en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_focos_de_calor_inicial_5xbkn/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_focos_de_calor_inicial_5xbkn"
    alt_label:
      - "sinacar:layer_focos_de_calor_inicial_5xbkn"
      - "geodatosbolivia_inra_sinacar_sinacar_layer_focos_de_calor_inicial_5xbkn"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_focos_de_calor_inicial_5xbkn/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14346
      sha256: "8bd3442bdafa2c019c0563edf03f43396c47b409b95f2154d6137e4893a973f1"
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_focos_de_calor_inicial_5xbkn/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 71381
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_focos_de_calor_inicial_5xbkn/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32300
      sha256: "eb76d816941801c99ba3bb4b2d190688b44504be88be831510aff01f22c97bd7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_focos_de_calor_inicial_5xbkn/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_focos_de_calor_inicial_5xbkn/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_focos_de_calor_inicial_5xbkn/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.831953, -20.132127, -57.741218, -10.74002]
---

# layer_focos_de_calor_inicial_5xbkn

Capa vectorial sinacar:layer_focos_de_calor_inicial_5xbkn de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sinacar:layer_focos_de_calor_inicial_5xbkn`[^metadata]
- **Fuente:** [Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)](../services/inra_sinacar.md)
- **Ítem Archive.org:** [`geodatosbolivia_inra_sinacar_sinacar_layer_focos_de_calor_inicial_5xbkn`](https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_focos_de_calor_inicial_5xbkn)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 160
- **Extensión WGS84:** `[-68.831953, -20.132127, -57.741218, -10.74002]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_focos_de_calor_inicial_5xbkn/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_focos_de_calor_inicial_5xbkn) (`https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_focos_de_calor_inicial_5xbkn`).
[^metadata]: Metadatos de sinacar:layer_focos_de_calor_inicial_5xbkn en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_focos_de_calor_inicial_5xbkn/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_focos_de_calor_inicial_5xbkn/datapackage.json`).
