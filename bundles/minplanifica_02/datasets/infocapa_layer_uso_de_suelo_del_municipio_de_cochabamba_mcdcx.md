---
type: "Dataset"
title: "layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx"
description: "Capa vectorial infocapa:layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx/metadata.json"
    title: "Metadatos de infocapa:layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx"
    alt_label:
      - "infocapa:layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx"
      - "geodatosbolivia_minplanifica_infocapa_layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8704407
      sha256: "e695f0e9f013789ccd7ae22d772d3ad15debe1656fe854912feadf03978de709"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26632891
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1628577
      sha256: "55658cf8eabf20472360f85865ac053495acecfa2f4f5225c44bdf8119dada8c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.218771, -17.503043, -66.087041, -17.333398]
---

# layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx

Capa vectorial infocapa:layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16141
- **Extensión WGS84:** `[-66.218771, -17.503043, -66.087041, -17.333398]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx`).
[^metadata]: Metadatos de infocapa:layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_uso_de_suelo_del_municipio_de_cochabamba_mcdcx/datapackage.json`).
