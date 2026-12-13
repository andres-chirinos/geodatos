---
type: "Dataset"
title: "layer_estaciones_hidrologicas_m5ubq"
description: "Capa vectorial infocapa:layer_estaciones_hidrologicas_m5ubq de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_estaciones_hidrologicas_m5ubq"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_estaciones_hidrologicas_m5ubq)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_hidrologicas_m5ubq/metadata.json"
    title: "Metadatos de infocapa:layer_estaciones_hidrologicas_m5ubq en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_hidrologicas_m5ubq/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_estaciones_hidrologicas_m5ubq"
    alt_label:
      - "infocapa:layer_estaciones_hidrologicas_m5ubq"
      - "geodatosbolivia_minplanifica_infocapa_layer_estaciones_hidrologicas_m5ubq"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_estaciones_hidrologicas_m5ubq/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20362
      sha256: "4ceb48d6242e79d02e38de5cb2913e357f51262dc4345162007b7ff293423feb"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_estaciones_hidrologicas_m5ubq/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 102907
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_estaciones_hidrologicas_m5ubq/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32115
      sha256: "49b688b70a14f934e8da99ca537308f6d9f44238f30788917fdcdc5e652d195b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_hidrologicas_m5ubq/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_hidrologicas_m5ubq/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_hidrologicas_m5ubq/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.576897, -21.809141, -62.775299, -10.537236]
---

# layer_estaciones_hidrologicas_m5ubq

Capa vectorial infocapa:layer_estaciones_hidrologicas_m5ubq de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_estaciones_hidrologicas_m5ubq`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_estaciones_hidrologicas_m5ubq`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_estaciones_hidrologicas_m5ubq)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 113
- **Extensión WGS84:** `[-69.576897, -21.809141, -62.775299, -10.537236]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_hidrologicas_m5ubq/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_estaciones_hidrologicas_m5ubq) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_estaciones_hidrologicas_m5ubq`).
[^metadata]: Metadatos de infocapa:layer_estaciones_hidrologicas_m5ubq en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_hidrologicas_m5ubq/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_hidrologicas_m5ubq/datapackage.json`).
