---
type: "Dataset"
title: "layer_establecimientos_de_6wb07"
description: "Capa vectorial infocapa:layer_establecimientos_de_6wb07 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_6wb07"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_6wb07)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_6wb07/metadata.json"
    title: "Metadatos de infocapa:layer_establecimientos_de_6wb07 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_6wb07/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_establecimientos_de_6wb07"
    alt_label:
      - "infocapa:layer_establecimientos_de_6wb07"
      - "geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_6wb07"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_6wb07/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4348
      sha256: "2a12613570405c960d0673b0b900fd1ef0f1516d74a3c86065d0f08ad9b87d7e"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_6wb07/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4635
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_6wb07/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18703
      sha256: "61ed376678632cb8c20243f955828e91948a5fe60a6de229f6c2e44e6c49a3cf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_6wb07/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_6wb07/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_6wb07/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.266216, -17.392932, -63.213773, -17.319811]
---

# layer_establecimientos_de_6wb07

Capa vectorial infocapa:layer_establecimientos_de_6wb07 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_establecimientos_de_6wb07`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_6wb07`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_6wb07)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-63.266216, -17.392932, -63.213773, -17.319811]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_6wb07/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_6wb07) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_establecimientos_de_6wb07`).
[^metadata]: Metadatos de infocapa:layer_establecimientos_de_6wb07 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_6wb07/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_establecimientos_de_6wb07/datapackage.json`).
