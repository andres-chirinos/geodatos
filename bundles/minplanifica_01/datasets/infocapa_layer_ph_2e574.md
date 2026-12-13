---
type: "Dataset"
title: "layer_ph_2e574"
description: "Capa vectorial infocapa:layer_ph_2e574 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_ph_2e574"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_ph_2e574)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_2e574/metadata.json"
    title: "Metadatos de infocapa:layer_ph_2e574 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_2e574/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_ph_2e574"
    alt_label:
      - "infocapa:layer_ph_2e574"
      - "geodatosbolivia_minplanifica_infocapa_layer_ph_2e574"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_ph_2e574/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16675732
      sha256: "78a68883feb603cf166068c16fd3b2bba6832bfed04259990c9809ef75422fce"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_ph_2e574/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 70177622
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_ph_2e574/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7918109
      sha256: "df9b1d3d725d918565b994ec40a05461abf356518903fc8284cd3f339f35f7fc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_2e574/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_2e574/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_2e574/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644337, -22.8917, -57.454434, -9.6735]
---

# layer_ph_2e574

Capa vectorial infocapa:layer_ph_2e574 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_ph_2e574`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_ph_2e574`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_ph_2e574)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5603
- **Extensión WGS84:** `[-69.644337, -22.8917, -57.454434, -9.6735]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_2e574/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_ph_2e574) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_ph_2e574`).
[^metadata]: Metadatos de infocapa:layer_ph_2e574 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_2e574/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_2e574/datapackage.json`).
