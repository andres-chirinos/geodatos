---
type: "Dataset"
title: "layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf"
description: "Capa vectorial infocapa:layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf/metadata.json"
    title: "Metadatos de infocapa:layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf"
    alt_label:
      - "infocapa:layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf"
      - "geodatosbolivia_minplanifica_infocapa_layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32944
      sha256: "80c71fd11152742dd5bc7946d61cd362d4cea64888e4901208a231b2fa415cde"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 269288
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 58739
      sha256: "159ebf33685b809e86b237faeb301fa41af400ec94910b45330ee9f77cbcbc4f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.182917, -16.82375, -67.62625, -16.30125]
---

# layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf

Capa vectorial infocapa:layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 278
- **Extensión WGS84:** `[-68.182917, -16.82375, -67.62625, -16.30125]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf`).
[^metadata]: Metadatos de infocapa:layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_caudales_de_la_cuenca_alta_rio_la_paz_i4chf/datapackage.json`).
