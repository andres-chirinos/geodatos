---
type: "Dataset"
title: "layer_categoria_de_las_plan_hzqcn"
description: "Capa vectorial infocapa:layer_categoria_de_las_plan_hzqcn de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_categoria_de_las_plan_hzqcn"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_categoria_de_las_plan_hzqcn)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_categoria_de_las_plan_hzqcn/metadata.json"
    title: "Metadatos de infocapa:layer_categoria_de_las_plan_hzqcn en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_categoria_de_las_plan_hzqcn/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_categoria_de_las_plan_hzqcn"
    alt_label:
      - "infocapa:layer_categoria_de_las_plan_hzqcn"
      - "geodatosbolivia_minplanifica_infocapa_layer_categoria_de_las_plan_hzqcn"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_categoria_de_las_plan_hzqcn/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 31355
      sha256: "ac7dd66a737cdce40a77efe0ae1615ee5dc2206ccd88420bb3c5a193ea7b59d4"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_categoria_de_las_plan_hzqcn/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 133408
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_categoria_de_las_plan_hzqcn/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51234
      sha256: "08c644950e47afbfceb67dc762cb542a3893e14b138c90ee498a1db3fab0bf4f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_categoria_de_las_plan_hzqcn/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_categoria_de_las_plan_hzqcn/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_categoria_de_las_plan_hzqcn/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.250556, -22.726516, -57.7155, -10.666]
---

# layer_categoria_de_las_plan_hzqcn

Capa vectorial infocapa:layer_categoria_de_las_plan_hzqcn de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_categoria_de_las_plan_hzqcn`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_categoria_de_las_plan_hzqcn`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_categoria_de_las_plan_hzqcn)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 158
- **Extensión WGS84:** `[-69.250556, -22.726516, -57.7155, -10.666]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_categoria_de_las_plan_hzqcn/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_categoria_de_las_plan_hzqcn) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_categoria_de_las_plan_hzqcn`).
[^metadata]: Metadatos de infocapa:layer_categoria_de_las_plan_hzqcn en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_categoria_de_las_plan_hzqcn/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_categoria_de_las_plan_hzqcn/datapackage.json`).
