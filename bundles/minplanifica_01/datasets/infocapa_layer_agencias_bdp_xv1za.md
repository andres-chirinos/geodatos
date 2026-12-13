---
type: "Dataset"
title: "layer_agencias_bdp_xv1za"
description: "Capa vectorial infocapa:layer_agencias_bdp_xv1za de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_agencias_bdp_xv1za"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_agencias_bdp_xv1za)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_agencias_bdp_xv1za/metadata.json"
    title: "Metadatos de infocapa:layer_agencias_bdp_xv1za en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_agencias_bdp_xv1za/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_agencias_bdp_xv1za"
    alt_label:
      - "infocapa:layer_agencias_bdp_xv1za"
      - "geodatosbolivia_minplanifica_infocapa_layer_agencias_bdp_xv1za"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_agencias_bdp_xv1za/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5341
      sha256: "0d0143004b6c7e6db3fce7ec5d0748aad6de32ffd896eebab38a551d5533eb59"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_agencias_bdp_xv1za/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11205
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_agencias_bdp_xv1za/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23154
      sha256: "8a1ead40ac82f15a83a190dfd1739e3681df285474f2b6237d83fd3e702c8789"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_agencias_bdp_xv1za/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_agencias_bdp_xv1za/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_agencias_bdp_xv1za/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.756995, -22.017774, -60.739535, -10.999775]
---

# layer_agencias_bdp_xv1za

Capa vectorial infocapa:layer_agencias_bdp_xv1za de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_agencias_bdp_xv1za`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_agencias_bdp_xv1za`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_agencias_bdp_xv1za)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 39
- **Extensión WGS84:** `[-68.756995, -22.017774, -60.739535, -10.999775]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_agencias_bdp_xv1za/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_agencias_bdp_xv1za) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_agencias_bdp_xv1za`).
[^metadata]: Metadatos de infocapa:layer_agencias_bdp_xv1za en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_agencias_bdp_xv1za/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_agencias_bdp_xv1za/datapackage.json`).
