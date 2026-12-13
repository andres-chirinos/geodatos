---
type: "Dataset"
title: "layer_1_geomorfologico_p0dn4"
description: "Capa vectorial infocapa:layer_1_geomorfologico_p0dn4 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_1_geomorfologico_p0dn4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_1_geomorfologico_p0dn4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_geomorfologico_p0dn4/metadata.json"
    title: "Metadatos de infocapa:layer_1_geomorfologico_p0dn4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_geomorfologico_p0dn4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_1_geomorfologico_p0dn4"
    alt_label:
      - "infocapa:layer_1_geomorfologico_p0dn4"
      - "geodatosbolivia_minplanifica_infocapa_layer_1_geomorfologico_p0dn4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_1_geomorfologico_p0dn4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18548253
      sha256: "27155020f20dec1cedfa3f33bd3d806ee23e5719f9da8c8e6210a09025a53d91"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_1_geomorfologico_p0dn4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 66477283
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_1_geomorfologico_p0dn4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5080212
      sha256: "5aa5a24e8025a3a337929d583d9c307fced6f3c722389dce4cab0921d5a7d823"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_geomorfologico_p0dn4/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_geomorfologico_p0dn4/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_geomorfologico_p0dn4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454643, -9.669664]
---

# layer_1_geomorfologico_p0dn4

Capa vectorial infocapa:layer_1_geomorfologico_p0dn4 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_1_geomorfologico_p0dn4`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_1_geomorfologico_p0dn4`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_1_geomorfologico_p0dn4)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5498
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454643, -9.669664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_geomorfologico_p0dn4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_1_geomorfologico_p0dn4) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_1_geomorfologico_p0dn4`).
[^metadata]: Metadatos de infocapa:layer_1_geomorfologico_p0dn4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_geomorfologico_p0dn4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_geomorfologico_p0dn4/datapackage.json`).
