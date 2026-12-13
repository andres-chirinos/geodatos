---
type: "Dataset"
title: "layer_1_isotermas_61ww1"
description: "Capa vectorial infocapa:layer_1_isotermas_61ww1 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_1_isotermas_61ww1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_1_isotermas_61ww1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_isotermas_61ww1/metadata.json"
    title: "Metadatos de infocapa:layer_1_isotermas_61ww1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_isotermas_61ww1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_1_isotermas_61ww1"
    alt_label:
      - "infocapa:layer_1_isotermas_61ww1"
      - "geodatosbolivia_minplanifica_infocapa_layer_1_isotermas_61ww1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_1_isotermas_61ww1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 90898
      sha256: "ba6d7ad626795fd4ba632b845397210355d357042b039def54aee2787d401e16"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_1_isotermas_61ww1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 246571
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_1_isotermas_61ww1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 75606
      sha256: "91460d5a6cb2e845d73c5785e9ed46bb1aceedcb4ab8b19e5b55013b04ef3ed4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_isotermas_61ww1/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_isotermas_61ww1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_isotermas_61ww1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.59259, -22.885086, -57.869597, -10.325463]
---

# layer_1_isotermas_61ww1

Capa vectorial infocapa:layer_1_isotermas_61ww1 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_1_isotermas_61ww1`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_1_isotermas_61ww1`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_1_isotermas_61ww1)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 415
- **Extensión WGS84:** `[-69.59259, -22.885086, -57.869597, -10.325463]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_isotermas_61ww1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_1_isotermas_61ww1) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_1_isotermas_61ww1`).
[^metadata]: Metadatos de infocapa:layer_1_isotermas_61ww1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_isotermas_61ww1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_isotermas_61ww1/datapackage.json`).
