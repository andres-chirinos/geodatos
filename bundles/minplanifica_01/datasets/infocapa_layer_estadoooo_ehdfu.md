---
type: "Dataset"
title: "layer_estadoooo_ehdfu"
description: "Capa vectorial infocapa:layer_estadoooo_ehdfu de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_estadoooo_ehdfu"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_estadoooo_ehdfu)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estadoooo_ehdfu/metadata.json"
    title: "Metadatos de infocapa:layer_estadoooo_ehdfu en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estadoooo_ehdfu/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_estadoooo_ehdfu"
    alt_label:
      - "infocapa:layer_estadoooo_ehdfu"
      - "geodatosbolivia_minplanifica_infocapa_layer_estadoooo_ehdfu"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_estadoooo_ehdfu/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32806
      sha256: "678a013b2cf20aa49c9e4c4a50e12efd59ef2c308c313355baef1c2868f04fe0"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_estadoooo_ehdfu/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 142907
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_estadoooo_ehdfu/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39975
      sha256: "5540d2d9b05ee0981b205368c7413224e5509b67850b3072e9f1971f0cfa3fec"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estadoooo_ehdfu/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estadoooo_ehdfu/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estadoooo_ehdfu/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.250556, -22.726516, -57.7155, -10.666]
---

# layer_estadoooo_ehdfu

Capa vectorial infocapa:layer_estadoooo_ehdfu de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_estadoooo_ehdfu`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_estadoooo_ehdfu`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_estadoooo_ehdfu)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 170
- **Extensión WGS84:** `[-69.250556, -22.726516, -57.7155, -10.666]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estadoooo_ehdfu/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_estadoooo_ehdfu) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_estadoooo_ehdfu`).
[^metadata]: Metadatos de infocapa:layer_estadoooo_ehdfu en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estadoooo_ehdfu/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estadoooo_ehdfu/datapackage.json`).
