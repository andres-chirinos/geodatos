---
type: "Dataset"
title: "layer_ph_en_los_suelos_ehr36g"
description: "Capa vectorial infocapa:layer_ph_en_los_suelos_ehr36g de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_ph_en_los_suelos_ehr36g"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_ph_en_los_suelos_ehr36g)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_en_los_suelos_ehr36g/metadata.json"
    title: "Metadatos de infocapa:layer_ph_en_los_suelos_ehr36g en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_en_los_suelos_ehr36g/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_ph_en_los_suelos_ehr36g"
    alt_label:
      - "infocapa:layer_ph_en_los_suelos_ehr36g"
      - "geodatosbolivia_minplanifica_infocapa_layer_ph_en_los_suelos_ehr36g"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_ph_en_los_suelos_ehr36g/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16642894
      sha256: "466d38b6f5bc1b4a9982be8699d26688ea6f2422fd5afa94eac5109ad41e7e5a"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_ph_en_los_suelos_ehr36g/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 69885515
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_ph_en_los_suelos_ehr36g/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7839426
      sha256: "58e99ee462157357d98a228a36ec04bb8f649e2caa985a2373411892522d97b2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_en_los_suelos_ehr36g/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_en_los_suelos_ehr36g/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_en_los_suelos_ehr36g/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644337, -22.8917, -57.454434, -9.6735]
---

# layer_ph_en_los_suelos_ehr36g

Capa vectorial infocapa:layer_ph_en_los_suelos_ehr36g de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_ph_en_los_suelos_ehr36g`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_ph_en_los_suelos_ehr36g`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_ph_en_los_suelos_ehr36g)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5603
- **Extensión WGS84:** `[-69.644337, -22.8917, -57.454434, -9.6735]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_en_los_suelos_ehr36g/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_ph_en_los_suelos_ehr36g) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_ph_en_los_suelos_ehr36g`).
[^metadata]: Metadatos de infocapa:layer_ph_en_los_suelos_ehr36g en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_en_los_suelos_ehr36g/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_en_los_suelos_ehr36g/datapackage.json`).
