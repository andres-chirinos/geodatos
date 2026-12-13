---
type: "Dataset"
title: "layer_sdfghmjnk_ei0zu"
description: "Capa vectorial infocapa:layer_sdfghmjnk_ei0zu de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sdfghmjnk_ei0zu"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_sdfghmjnk_ei0zu)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghmjnk_ei0zu/metadata.json"
    title: "Metadatos de infocapa:layer_sdfghmjnk_ei0zu en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghmjnk_ei0zu/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_sdfghmjnk_ei0zu"
    alt_label:
      - "infocapa:layer_sdfghmjnk_ei0zu"
      - "geodatosbolivia_minplanifica_infocapa_layer_sdfghmjnk_ei0zu"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sdfghmjnk_ei0zu/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7346720
      sha256: "22c44fd9ebbf2c301fc7aec3c85513f94592c4451a1e5f6d2cd890d7f064e528"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sdfghmjnk_ei0zu/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23646972
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sdfghmjnk_ei0zu/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1879771
      sha256: "dd72ea3a053604e8a32abcca3de7bc91c09f54e047cf35cc39b493fe5351f682"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghmjnk_ei0zu/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghmjnk_ei0zu/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghmjnk_ei0zu/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# layer_sdfghmjnk_ei0zu

Capa vectorial infocapa:layer_sdfghmjnk_ei0zu de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_sdfghmjnk_ei0zu`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_sdfghmjnk_ei0zu`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sdfghmjnk_ei0zu)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 340
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghmjnk_ei0zu/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_sdfghmjnk_ei0zu) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sdfghmjnk_ei0zu`).
[^metadata]: Metadatos de infocapa:layer_sdfghmjnk_ei0zu en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghmjnk_ei0zu/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdfghmjnk_ei0zu/datapackage.json`).
