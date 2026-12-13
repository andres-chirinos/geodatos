---
type: "Dataset"
title: "layer_plan_uso_de_suelos_potosi_ygd0a"
description: "Capa vectorial infocapa:layer_plan_uso_de_suelos_potosi_ygd0a de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_potosi_ygd0a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_potosi_ygd0a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_potosi_ygd0a/metadata.json"
    title: "Metadatos de infocapa:layer_plan_uso_de_suelos_potosi_ygd0a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_potosi_ygd0a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_plan_uso_de_suelos_potosi_ygd0a"
    alt_label:
      - "infocapa:layer_plan_uso_de_suelos_potosi_ygd0a"
      - "geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_potosi_ygd0a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_potosi_ygd0a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1843663
      sha256: "fa87e4742f4c75186c4c2ac158ce28a12797bc6df5ab50eb9b650c3879d08057"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_potosi_ygd0a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6294800
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_potosi_ygd0a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 721919
      sha256: "92ccccd08846d562504786d37fffdcee6c7055a1bfb83d8f21c80f3784c26384"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_potosi_ygd0a/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_potosi_ygd0a/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_potosi_ygd0a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.774265, -22.906813, -64.712828, -17.792016]
---

# layer_plan_uso_de_suelos_potosi_ygd0a

Capa vectorial infocapa:layer_plan_uso_de_suelos_potosi_ygd0a de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_plan_uso_de_suelos_potosi_ygd0a`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_potosi_ygd0a`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_potosi_ygd0a)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 426
- **Extensión WGS84:** `[-68.774265, -22.906813, -64.712828, -17.792016]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_potosi_ygd0a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_potosi_ygd0a) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_uso_de_suelos_potosi_ygd0a`).
[^metadata]: Metadatos de infocapa:layer_plan_uso_de_suelos_potosi_ygd0a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_potosi_ygd0a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_uso_de_suelos_potosi_ygd0a/datapackage.json`).
