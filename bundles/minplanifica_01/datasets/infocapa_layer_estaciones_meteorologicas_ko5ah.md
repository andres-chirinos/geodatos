---
type: "Dataset"
title: "layer_estaciones_meteorologicas_ko5ah"
description: "Capa vectorial infocapa:layer_estaciones_meteorologicas_ko5ah de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_estaciones_meteorologicas_ko5ah"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_estaciones_meteorologicas_ko5ah)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_meteorologicas_ko5ah/metadata.json"
    title: "Metadatos de infocapa:layer_estaciones_meteorologicas_ko5ah en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_meteorologicas_ko5ah/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_estaciones_meteorologicas_ko5ah"
    alt_label:
      - "infocapa:layer_estaciones_meteorologicas_ko5ah"
      - "geodatosbolivia_minplanifica_infocapa_layer_estaciones_meteorologicas_ko5ah"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_estaciones_meteorologicas_ko5ah/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 46561
      sha256: "e7adf8bac4049eff3ede95e813a896c905104ccbb6e450f3c013eb2e601eea9e"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_estaciones_meteorologicas_ko5ah/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 347296
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_estaciones_meteorologicas_ko5ah/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48320
      sha256: "03ea80fde01aff4548ac1a3a09e86d62f1ee3684bda56d2b0b51b38a38d89774"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_meteorologicas_ko5ah/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_meteorologicas_ko5ah/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_meteorologicas_ko5ah/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.4864, -22.78611, -57.819167, -10.813773]
---

# layer_estaciones_meteorologicas_ko5ah

Capa vectorial infocapa:layer_estaciones_meteorologicas_ko5ah de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_estaciones_meteorologicas_ko5ah`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_estaciones_meteorologicas_ko5ah`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_estaciones_meteorologicas_ko5ah)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 404
- **Extensión WGS84:** `[-69.4864, -22.78611, -57.819167, -10.813773]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_meteorologicas_ko5ah/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_estaciones_meteorologicas_ko5ah) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_estaciones_meteorologicas_ko5ah`).
[^metadata]: Metadatos de infocapa:layer_estaciones_meteorologicas_ko5ah en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_meteorologicas_ko5ah/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_estaciones_meteorologicas_ko5ah/datapackage.json`).
