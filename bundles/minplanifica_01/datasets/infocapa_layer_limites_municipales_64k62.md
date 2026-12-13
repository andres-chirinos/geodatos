---
type: "Dataset"
title: "layer_limites_municipales_64k62"
description: "Capa vectorial infocapa:layer_limites_municipales_64k62 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_limites_municipales_64k62"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_limites_municipales_64k62)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_limites_municipales_64k62/metadata.json"
    title: "Metadatos de infocapa:layer_limites_municipales_64k62 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_limites_municipales_64k62/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_limites_municipales_64k62"
    alt_label:
      - "infocapa:layer_limites_municipales_64k62"
      - "geodatosbolivia_minplanifica_infocapa_layer_limites_municipales_64k62"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_limites_municipales_64k62/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8249234
      sha256: "df1180983f4fee938ac22b297376d799f4db672e0ae46848759980043e5de010"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_limites_municipales_64k62/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27705717
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_limites_municipales_64k62/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1916436
      sha256: "e8a878519331e767341fb06216957b4eca554e69bc182f90e9b10e949673bffd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_limites_municipales_64k62/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_limites_municipales_64k62/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_limites_municipales_64k62/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# layer_limites_municipales_64k62

Capa vectorial infocapa:layer_limites_municipales_64k62 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_limites_municipales_64k62`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_limites_municipales_64k62`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_limites_municipales_64k62)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 350
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_limites_municipales_64k62/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_limites_municipales_64k62) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_limites_municipales_64k62`).
[^metadata]: Metadatos de infocapa:layer_limites_municipales_64k62 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_limites_municipales_64k62/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_limites_municipales_64k62/datapackage.json`).
