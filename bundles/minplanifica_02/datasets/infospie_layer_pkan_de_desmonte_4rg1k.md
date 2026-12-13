---
type: "Dataset"
title: "layer_pkan_de_desmonte_4rg1k"
description: "Capa vectorial infospie:layer_pkan_de_desmonte_4rg1k de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_pkan_de_desmonte_4rg1k"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_pkan_de_desmonte_4rg1k)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_pkan_de_desmonte_4rg1k/metadata.json"
    title: "Metadatos de infospie:layer_pkan_de_desmonte_4rg1k en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_pkan_de_desmonte_4rg1k/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_pkan_de_desmonte_4rg1k"
    alt_label:
      - "infospie:layer_pkan_de_desmonte_4rg1k"
      - "geodatosbolivia_minplanifica_infospie_layer_pkan_de_desmonte_4rg1k"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_pkan_de_desmonte_4rg1k/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1737193
      sha256: "96a22d1a6b2da717bc2ee5ddcda9b7d6aeafd601bd1c7c4f18807c9d824da7c8"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_pkan_de_desmonte_4rg1k/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7250472
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_pkan_de_desmonte_4rg1k/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 439144
      sha256: "8886599a28936cfdfe17f4e71eb60ebd0c014c98b1fca43e7d80b660c216b4dc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_pkan_de_desmonte_4rg1k/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_pkan_de_desmonte_4rg1k/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_pkan_de_desmonte_4rg1k/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.439206, -22.730196, -57.604395, -10.17255]
---

# layer_pkan_de_desmonte_4rg1k

Capa vectorial infospie:layer_pkan_de_desmonte_4rg1k de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_pkan_de_desmonte_4rg1k`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_pkan_de_desmonte_4rg1k`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_pkan_de_desmonte_4rg1k)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11346
- **Extensión WGS84:** `[-69.439206, -22.730196, -57.604395, -10.17255]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_pkan_de_desmonte_4rg1k/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_pkan_de_desmonte_4rg1k) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_pkan_de_desmonte_4rg1k`).
[^metadata]: Metadatos de infospie:layer_pkan_de_desmonte_4rg1k en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_pkan_de_desmonte_4rg1k/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_pkan_de_desmonte_4rg1k/datapackage.json`).
