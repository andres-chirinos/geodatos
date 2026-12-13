---
type: "Dataset"
title: "layer_riesgo_por_contaminacion_minera_sg5vs"
description: "Capa vectorial infocapa:layer_riesgo_por_contaminacion_minera_sg5vs de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_riesgo_por_contaminacion_minera_sg5vs"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_riesgo_por_contaminacion_minera_sg5vs)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_riesgo_por_contaminacion_minera_sg5vs/metadata.json"
    title: "Metadatos de infocapa:layer_riesgo_por_contaminacion_minera_sg5vs en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_riesgo_por_contaminacion_minera_sg5vs/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-07-21T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_riesgo_por_contaminacion_minera_sg5vs"
    alt_label:
      - "infocapa:layer_riesgo_por_contaminacion_minera_sg5vs"
      - "geodatosbolivia_minplanifica_infocapa_layer_riesgo_por_contaminacion_minera_sg5vs"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_riesgo_por_contaminacion_minera_sg5vs/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 925071
      sha256: "4e181b70220449cc0d4afd58095055dbc0527c2cd0525d63e70b820607c09c27"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_riesgo_por_contaminacion_minera_sg5vs/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3084129
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_riesgo_por_contaminacion_minera_sg5vs/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 182042
      sha256: "40d655cd41045065f2729fa92ebb74cb4aac5531915f57851f129198523be493"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_riesgo_por_contaminacion_minera_sg5vs/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_riesgo_por_contaminacion_minera_sg5vs/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_riesgo_por_contaminacion_minera_sg5vs/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538098, -16.413009, -67.22733, -15.102894]
---

# layer_riesgo_por_contaminacion_minera_sg5vs

Capa vectorial infocapa:layer_riesgo_por_contaminacion_minera_sg5vs de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_riesgo_por_contaminacion_minera_sg5vs`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_riesgo_por_contaminacion_minera_sg5vs`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_riesgo_por_contaminacion_minera_sg5vs)[^archive]
- **Fecha de archivado:** `2026-07-21`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 434
- **Extensión WGS84:** `[-68.538098, -16.413009, -67.22733, -15.102894]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_riesgo_por_contaminacion_minera_sg5vs/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_riesgo_por_contaminacion_minera_sg5vs) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_riesgo_por_contaminacion_minera_sg5vs`).
[^metadata]: Metadatos de infocapa:layer_riesgo_por_contaminacion_minera_sg5vs en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_riesgo_por_contaminacion_minera_sg5vs/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_riesgo_por_contaminacion_minera_sg5vs/datapackage.json`).
