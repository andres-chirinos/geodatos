---
type: "Dataset"
title: "layer_mancha_urbana_cocha_mhm1d"
description: "Capa vectorial infocapa:layer_mancha_urbana_cocha_mhm1d de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_mancha_urbana_cocha_mhm1d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_mancha_urbana_cocha_mhm1d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_mancha_urbana_cocha_mhm1d/metadata.json"
    title: "Metadatos de infocapa:layer_mancha_urbana_cocha_mhm1d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_mancha_urbana_cocha_mhm1d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_mancha_urbana_cocha_mhm1d"
    alt_label:
      - "infocapa:layer_mancha_urbana_cocha_mhm1d"
      - "geodatosbolivia_minplanifica_infocapa_layer_mancha_urbana_cocha_mhm1d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_mancha_urbana_cocha_mhm1d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 36892
      sha256: "1d94841e27f22feb7d0c5210cc02b1e3ea8b40c8f516e6275980683542699563"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_mancha_urbana_cocha_mhm1d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 144436
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_mancha_urbana_cocha_mhm1d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35627
      sha256: "22ed083975086f5e9386cc36a911a152170307dc4f79db934446093525e24923"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_mancha_urbana_cocha_mhm1d/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_mancha_urbana_cocha_mhm1d/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_mancha_urbana_cocha_mhm1d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.256398, -17.412563, -66.207379, -17.350099]
---

# layer_mancha_urbana_cocha_mhm1d

Capa vectorial infocapa:layer_mancha_urbana_cocha_mhm1d de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_mancha_urbana_cocha_mhm1d`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_mancha_urbana_cocha_mhm1d`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_mancha_urbana_cocha_mhm1d)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-66.256398, -17.412563, -66.207379, -17.350099]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_mancha_urbana_cocha_mhm1d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_mancha_urbana_cocha_mhm1d) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_mancha_urbana_cocha_mhm1d`).
[^metadata]: Metadatos de infocapa:layer_mancha_urbana_cocha_mhm1d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_mancha_urbana_cocha_mhm1d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_mancha_urbana_cocha_mhm1d/datapackage.json`).
