---
type: "Dataset"
title: "layer_plan_general_de_manejo_forestal_ghxaa"
description: "Capa vectorial sinacar:layer_plan_general_de_manejo_forestal_ghxaa de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_plan_general_de_manejo_forestal_ghxaa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_plan_general_de_manejo_forestal_ghxaa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_general_de_manejo_forestal_ghxaa/metadata.json"
    title: "Metadatos de sinacar:layer_plan_general_de_manejo_forestal_ghxaa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_general_de_manejo_forestal_ghxaa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_plan_general_de_manejo_forestal_ghxaa"
    alt_label:
      - "sinacar:layer_plan_general_de_manejo_forestal_ghxaa"
      - "geodatosbolivia_inra_sinacar_sinacar_layer_plan_general_de_manejo_forestal_ghxaa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_plan_general_de_manejo_forestal_ghxaa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3428998
      sha256: "0fdc9ee7efe54bef91b99ecf7412e85d30713198f8acfcfcbc506eeaf758cf0e"
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_plan_general_de_manejo_forestal_ghxaa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15189283
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_plan_general_de_manejo_forestal_ghxaa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1013578
      sha256: "78b38cce8a1bcb83b4cb5462727bb0d57ef512b838650211ef9be529b899235f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_general_de_manejo_forestal_ghxaa/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_general_de_manejo_forestal_ghxaa/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_general_de_manejo_forestal_ghxaa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567822, -22.347644, -57.55972, -9.836915]
---

# layer_plan_general_de_manejo_forestal_ghxaa

Capa vectorial sinacar:layer_plan_general_de_manejo_forestal_ghxaa de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sinacar:layer_plan_general_de_manejo_forestal_ghxaa`[^metadata]
- **Fuente:** [Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)](../services/inra_sinacar.md)
- **Ítem Archive.org:** [`geodatosbolivia_inra_sinacar_sinacar_layer_plan_general_de_manejo_forestal_ghxaa`](https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_plan_general_de_manejo_forestal_ghxaa)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11022
- **Extensión WGS84:** `[-69.567822, -22.347644, -57.55972, -9.836915]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_general_de_manejo_forestal_ghxaa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_plan_general_de_manejo_forestal_ghxaa) (`https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_plan_general_de_manejo_forestal_ghxaa`).
[^metadata]: Metadatos de sinacar:layer_plan_general_de_manejo_forestal_ghxaa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_general_de_manejo_forestal_ghxaa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_plan_general_de_manejo_forestal_ghxaa/datapackage.json`).
