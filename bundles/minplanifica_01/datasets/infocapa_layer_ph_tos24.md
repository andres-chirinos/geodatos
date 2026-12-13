---
type: "Dataset"
title: "layer_ph_tos24"
description: "Capa vectorial infocapa:layer_ph_tos24 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_ph_tos24"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_ph_tos24)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_tos24/metadata.json"
    title: "Metadatos de infocapa:layer_ph_tos24 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_tos24/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_ph_tos24"
    alt_label:
      - "infocapa:layer_ph_tos24"
      - "geodatosbolivia_minplanifica_infocapa_layer_ph_tos24"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_ph_tos24/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16430471
      sha256: "198f319921de9f4de55daf7c352b4189b600204e71e0cb07ab5ea96c11eca230"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_ph_tos24/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 69661950
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_ph_tos24/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7742480
      sha256: "6659a21e1108bbd71129995dc9cf23fe641a689b15b5ac659fbc3fbe185264d0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_tos24/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_tos24/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_tos24/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644337, -22.8917, -57.454434, -9.6735]
---

# layer_ph_tos24

Capa vectorial infocapa:layer_ph_tos24 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_ph_tos24`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_ph_tos24`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_ph_tos24)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5603
- **Extensión WGS84:** `[-69.644337, -22.8917, -57.454434, -9.6735]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_tos24/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_ph_tos24) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_ph_tos24`).
[^metadata]: Metadatos de infocapa:layer_ph_tos24 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_tos24/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_ph_tos24/datapackage.json`).
