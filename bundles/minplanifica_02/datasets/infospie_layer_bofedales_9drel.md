---
type: "Dataset"
title: "layer_bofedales_9drel"
description: "Capa vectorial infospie:layer_bofedales_9drel de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_bofedales_9drel"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_bofedales_9drel)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_bofedales_9drel/metadata.json"
    title: "Metadatos de infospie:layer_bofedales_9drel en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_bofedales_9drel/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_bofedales_9drel"
    alt_label:
      - "infospie:layer_bofedales_9drel"
      - "geodatosbolivia_minplanifica_infospie_layer_bofedales_9drel"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_bofedales_9drel/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 717260
      sha256: "817f1c6ded97aa7348943dda6661cf4392293ddeff62fc2d098a802c3d12ce33"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_bofedales_9drel/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1616097
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_bofedales_9drel/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 117055
      sha256: "aeaea817e325324fcf340a6a131e40cf20724e80248a8491c768185746e3234e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_bofedales_9drel/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_bofedales_9drel/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_bofedales_9drel/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.154534, -16.811628, -67.700663, -16.310556]
---

# layer_bofedales_9drel

Capa vectorial infospie:layer_bofedales_9drel de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_bofedales_9drel`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_bofedales_9drel`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_bofedales_9drel)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 394
- **Extensión WGS84:** `[-68.154534, -16.811628, -67.700663, -16.310556]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_bofedales_9drel/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_bofedales_9drel) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_bofedales_9drel`).
[^metadata]: Metadatos de infospie:layer_bofedales_9drel en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_bofedales_9drel/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_bofedales_9drel/datapackage.json`).
