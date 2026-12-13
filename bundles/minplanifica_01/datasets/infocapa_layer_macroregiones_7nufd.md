---
type: "Dataset"
title: "layer_macroregiones_7nufd"
description: "Capa vectorial infocapa:layer_macroregiones_7nufd de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_7nufd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_macroregiones_7nufd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_7nufd/metadata.json"
    title: "Metadatos de infocapa:layer_macroregiones_7nufd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_7nufd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_macroregiones_7nufd"
    alt_label:
      - "infocapa:layer_macroregiones_7nufd"
      - "geodatosbolivia_minplanifica_infocapa_layer_macroregiones_7nufd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_7nufd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9831081
      sha256: "50d8752f8c8bba46517975719b46b66d1100be1ccdf6001347942862d3bdf2f7"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_7nufd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44148420
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_7nufd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2007987
      sha256: "978799c24fcefa268553f4e0d875842f090151c901506e82b983832fb1522c8c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_7nufd/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_7nufd/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_7nufd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# layer_macroregiones_7nufd

Capa vectorial infocapa:layer_macroregiones_7nufd de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_macroregiones_7nufd`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_macroregiones_7nufd`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_7nufd)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1778
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_7nufd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_macroregiones_7nufd) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_macroregiones_7nufd`).
[^metadata]: Metadatos de infocapa:layer_macroregiones_7nufd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_7nufd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_macroregiones_7nufd/datapackage.json`).
