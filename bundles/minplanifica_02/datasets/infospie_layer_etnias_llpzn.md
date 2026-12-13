---
type: "Dataset"
title: "layer_etnias_llpzn"
description: "Capa vectorial infospie:layer_etnias_llpzn de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_etnias_llpzn"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_etnias_llpzn)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_etnias_llpzn/metadata.json"
    title: "Metadatos de infospie:layer_etnias_llpzn en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_etnias_llpzn/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_etnias_llpzn"
    alt_label:
      - "infospie:layer_etnias_llpzn"
      - "geodatosbolivia_minplanifica_infospie_layer_etnias_llpzn"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_etnias_llpzn/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2033081
      sha256: "469d57aec07c2e41099589f5146e593970c640c954c6b660bea44d28246e6870"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_etnias_llpzn/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13792350
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_etnias_llpzn/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 452574
      sha256: "66be495759e6fb82f5a07cb5d8e5830ae5a36208bb3c20bcd9952637925cfbc4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_etnias_llpzn/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_etnias_llpzn/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_etnias_llpzn/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.575682, -22.56906, -58.304072, -9.955816]
---

# layer_etnias_llpzn

Capa vectorial infospie:layer_etnias_llpzn de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_etnias_llpzn`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_etnias_llpzn`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_etnias_llpzn)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 610
- **Extensión WGS84:** `[-69.575682, -22.56906, -58.304072, -9.955816]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_etnias_llpzn/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_etnias_llpzn) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_etnias_llpzn`).
[^metadata]: Metadatos de infospie:layer_etnias_llpzn en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_etnias_llpzn/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_etnias_llpzn/datapackage.json`).
