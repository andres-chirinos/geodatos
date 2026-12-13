---
type: "Dataset"
title: "layer_plan_de_desmonte_kzo3m"
description: "Capa vectorial sinacar:layer_plan_de_desmonte_kzo3m de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_plan_de_desmonte_kzo3m"
    title: "Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_plan_de_desmonte_kzo3m)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_de_desmonte_kzo3m/metadata.json"
    title: "Metadatos de sinacar:layer_plan_de_desmonte_kzo3m en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_de_desmonte_kzo3m/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_plan_de_desmonte_kzo3m"
    alt_label:
      - "sinacar:layer_plan_de_desmonte_kzo3m"
      - "geodatosbolivia_inra_sinacar_sinacar_layer_plan_de_desmonte_kzo3m"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_plan_de_desmonte_kzo3m/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 848337
      sha256: "944e91c6b51e4396b5263a07e55c18c7c4a4f08b66c5b1f7b0b1bb3d70b50fb1"
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_plan_de_desmonte_kzo3m/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3478401
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_plan_de_desmonte_kzo3m/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 229233
      sha256: "af4aaf3a384dac291d597b01dc01b9b7369fa729499138541d76a93cedacc08c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_de_desmonte_kzo3m/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_de_desmonte_kzo3m/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_de_desmonte_kzo3m/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.439206, -22.730196, -57.604395, -10.445303]
---

# layer_plan_de_desmonte_kzo3m

Capa vectorial sinacar:layer_plan_de_desmonte_kzo3m de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sinacar:layer_plan_de_desmonte_kzo3m`[^metadata]
- **Fuente:** [Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)](../services/inra_sinacar.md)
- **Ítem Archive.org:** [`geodatosbolivia_inra_sinacar_sinacar_layer_plan_de_desmonte_kzo3m`](https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_plan_de_desmonte_kzo3m)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6096
- **Extensión WGS84:** `[-69.439206, -22.730196, -57.604395, -10.445303]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_de_desmonte_kzo3m/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_plan_de_desmonte_kzo3m) (`https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_plan_de_desmonte_kzo3m`).
[^metadata]: Metadatos de sinacar:layer_plan_de_desmonte_kzo3m en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_de_desmonte_kzo3m/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_de_desmonte_kzo3m/datapackage.json`).
