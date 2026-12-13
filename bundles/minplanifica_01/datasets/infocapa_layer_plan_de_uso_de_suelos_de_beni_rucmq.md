---
type: "Dataset"
title: "layer_plan_de_uso_de_suelos__de_beni_rucmq"
description: "Capa vectorial infocapa:layer_plan_de_uso_de_suelos__de_beni_rucmq de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_de_uso_de_suelos_de_beni_rucmq"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_plan_de_uso_de_suelos_de_beni_rucmq)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_uso_de_suelos_de_beni_rucmq/metadata.json"
    title: "Metadatos de infocapa:layer_plan_de_uso_de_suelos__de_beni_rucmq en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_uso_de_suelos_de_beni_rucmq/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_plan_de_uso_de_suelos__de_beni_rucmq"
    alt_label:
      - "infocapa:layer_plan_de_uso_de_suelos__de_beni_rucmq"
      - "geodatosbolivia_minplanifica_infocapa_layer_plan_de_uso_de_suelos_de_beni_rucmq"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_de_uso_de_suelos_de_beni_rucmq/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1683062
      sha256: "dfe796e3b5d3d55f05c86cccca9d6d46c687da0e195133c89a11217780fccceb"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_de_uso_de_suelos_de_beni_rucmq/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17172261
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_de_uso_de_suelos_de_beni_rucmq/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1394074
      sha256: "b928b41e5443511bee0834af44dd9b9fb64430b1f9f696b3acf4039f2cbec2e8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_uso_de_suelos_de_beni_rucmq/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_uso_de_suelos_de_beni_rucmq/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_uso_de_suelos_de_beni_rucmq/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.563599, -16.755337, -61.502197, -10.382342]
---

# layer_plan_de_uso_de_suelos__de_beni_rucmq

Capa vectorial infocapa:layer_plan_de_uso_de_suelos__de_beni_rucmq de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_plan_de_uso_de_suelos__de_beni_rucmq`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_plan_de_uso_de_suelos_de_beni_rucmq`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_de_uso_de_suelos_de_beni_rucmq)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2296
- **Extensión WGS84:** `[-67.563599, -16.755337, -61.502197, -10.382342]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_uso_de_suelos_de_beni_rucmq/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_plan_de_uso_de_suelos_de_beni_rucmq) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_de_uso_de_suelos_de_beni_rucmq`).
[^metadata]: Metadatos de infocapa:layer_plan_de_uso_de_suelos__de_beni_rucmq en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_uso_de_suelos_de_beni_rucmq/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_uso_de_suelos_de_beni_rucmq/datapackage.json`).
