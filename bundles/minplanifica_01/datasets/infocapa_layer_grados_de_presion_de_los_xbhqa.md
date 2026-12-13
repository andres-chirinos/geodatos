---
type: "Dataset"
title: "layer_grados_de_presion_de_los_xbhqa"
description: "Capa vectorial infocapa:layer_grados_de_presion_de_los_xbhqa de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_grados_de_presion_de_los_xbhqa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_grados_de_presion_de_los_xbhqa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_grados_de_presion_de_los_xbhqa/metadata.json"
    title: "Metadatos de infocapa:layer_grados_de_presion_de_los_xbhqa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_grados_de_presion_de_los_xbhqa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_grados_de_presion_de_los_xbhqa"
    alt_label:
      - "infocapa:layer_grados_de_presion_de_los_xbhqa"
      - "geodatosbolivia_minplanifica_infocapa_layer_grados_de_presion_de_los_xbhqa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_grados_de_presion_de_los_xbhqa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 41560
      sha256: "771f71ed2565cb7559c27060d213cfba7f9ca67a474f3bf439658ad1072949d2"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_grados_de_presion_de_los_xbhqa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 148174
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_grados_de_presion_de_los_xbhqa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 83005
      sha256: "e7120643dcd27d192c2c93f5f50de401e51b41307dfea85ca0d73796e0f521fc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_grados_de_presion_de_los_xbhqa/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_grados_de_presion_de_los_xbhqa/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_grados_de_presion_de_los_xbhqa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.698162, -20.241786, -63.2929, -19.860009]
---

# layer_grados_de_presion_de_los_xbhqa

Capa vectorial infocapa:layer_grados_de_presion_de_los_xbhqa de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_grados_de_presion_de_los_xbhqa`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_grados_de_presion_de_los_xbhqa`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_grados_de_presion_de_los_xbhqa)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-63.698162, -20.241786, -63.2929, -19.860009]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_grados_de_presion_de_los_xbhqa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_grados_de_presion_de_los_xbhqa) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_grados_de_presion_de_los_xbhqa`).
[^metadata]: Metadatos de infocapa:layer_grados_de_presion_de_los_xbhqa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_grados_de_presion_de_los_xbhqa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_grados_de_presion_de_los_xbhqa/datapackage.json`).
