---
type: "Dataset"
title: "layer_plan_de_uso_de_suelos_de_tarija_wzzob"
description: "Capa vectorial infocapa:layer_plan_de_uso_de_suelos_de_tarija_wzzob de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_de_uso_de_suelos_de_tarija_wzzob"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_plan_de_uso_de_suelos_de_tarija_wzzob)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_uso_de_suelos_de_tarija_wzzob/metadata.json"
    title: "Metadatos de infocapa:layer_plan_de_uso_de_suelos_de_tarija_wzzob en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_uso_de_suelos_de_tarija_wzzob/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_plan_de_uso_de_suelos_de_tarija_wzzob"
    alt_label:
      - "infocapa:layer_plan_de_uso_de_suelos_de_tarija_wzzob"
      - "geodatosbolivia_minplanifica_infocapa_layer_plan_de_uso_de_suelos_de_tarija_wzzob"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_de_uso_de_suelos_de_tarija_wzzob/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 591586
      sha256: "2d04d15cda1130d2f2890229216d39a25f1f3fa97ad02b063e4d11aa9d32e4bf"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_de_uso_de_suelos_de_tarija_wzzob/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2064941
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_plan_de_uso_de_suelos_de_tarija_wzzob/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 333707
      sha256: "511da2857d3e9c956e7807a30f5a118618781fbee9ad11dc1f0771bdbbf03907"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_uso_de_suelos_de_tarija_wzzob/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_uso_de_suelos_de_tarija_wzzob/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_uso_de_suelos_de_tarija_wzzob/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.418067, -22.914055, -62.260631, -20.886504]
---

# layer_plan_de_uso_de_suelos_de_tarija_wzzob

Capa vectorial infocapa:layer_plan_de_uso_de_suelos_de_tarija_wzzob de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_plan_de_uso_de_suelos_de_tarija_wzzob`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_plan_de_uso_de_suelos_de_tarija_wzzob`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_de_uso_de_suelos_de_tarija_wzzob)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 388
- **Extensión WGS84:** `[-65.418067, -22.914055, -62.260631, -20.886504]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_uso_de_suelos_de_tarija_wzzob/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_plan_de_uso_de_suelos_de_tarija_wzzob) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_plan_de_uso_de_suelos_de_tarija_wzzob`).
[^metadata]: Metadatos de infocapa:layer_plan_de_uso_de_suelos_de_tarija_wzzob en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_uso_de_suelos_de_tarija_wzzob/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_plan_de_uso_de_suelos_de_tarija_wzzob/datapackage.json`).
