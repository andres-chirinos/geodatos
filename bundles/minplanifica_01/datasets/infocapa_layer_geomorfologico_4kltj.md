---
type: "Dataset"
title: "layer_geomorfologico_4kltj"
description: "Capa vectorial infocapa:layer_geomorfologico_4kltj de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_geomorfologico_4kltj"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_geomorfologico_4kltj)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geomorfologico_4kltj/metadata.json"
    title: "Metadatos de infocapa:layer_geomorfologico_4kltj en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geomorfologico_4kltj/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_geomorfologico_4kltj"
    alt_label:
      - "infocapa:layer_geomorfologico_4kltj"
      - "geodatosbolivia_minplanifica_infocapa_layer_geomorfologico_4kltj"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_geomorfologico_4kltj/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18187145
      sha256: "221b64a6112dffecc89931ef4c418f2145f799e578098cfb07d775f4861c03e0"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_geomorfologico_4kltj/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 64282052
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_geomorfologico_4kltj/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5002145
      sha256: "b7cc694cafda991da0da515d145b0cd49bf1b2473ff47b501ce4dfaa3336a13e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geomorfologico_4kltj/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geomorfologico_4kltj/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geomorfologico_4kltj/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454643, -9.669664]
---

# layer_geomorfologico_4kltj

Capa vectorial infocapa:layer_geomorfologico_4kltj de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_geomorfologico_4kltj`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_geomorfologico_4kltj`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_geomorfologico_4kltj)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5498
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454643, -9.669664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geomorfologico_4kltj/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_geomorfologico_4kltj) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_geomorfologico_4kltj`).
[^metadata]: Metadatos de infocapa:layer_geomorfologico_4kltj en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geomorfologico_4kltj/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geomorfologico_4kltj/datapackage.json`).
