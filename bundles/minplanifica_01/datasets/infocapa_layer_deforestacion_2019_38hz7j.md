---
type: "Dataset"
title: "layer_deforestacion_2019_38hz7j"
description: "Capa vectorial infocapa:layer_deforestacion_2019_38hz7j de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2019_38hz7j"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2019_38hz7j)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2019_38hz7j/metadata.json"
    title: "Metadatos de infocapa:layer_deforestacion_2019_38hz7j en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2019_38hz7j/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_deforestacion_2019_38hz7j"
    alt_label:
      - "infocapa:layer_deforestacion_2019_38hz7j"
      - "geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2019_38hz7j"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2019_38hz7j/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10981611
      sha256: "95f0f1131868e8213532ba07fcd66e8a03c607de78861ed9d44e855fc2ad15a3"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2019_38hz7j/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 135815144
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2019_38hz7j/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6555322
      sha256: "3a58b191ccc18b5e171cc3137a4f919df83b073b5196b16cffaa7d19c74d5084"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2019_38hz7j/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2019_38hz7j/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2019_38hz7j/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.559517, -22.865807, -57.457863, -9.684018]
---

# layer_deforestacion_2019_38hz7j

Capa vectorial infocapa:layer_deforestacion_2019_38hz7j de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_deforestacion_2019_38hz7j`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2019_38hz7j`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2019_38hz7j)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 205331
- **Extensión WGS84:** `[-69.559517, -22.865807, -57.457863, -9.684018]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2019_38hz7j/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2019_38hz7j) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deforestacion_2019_38hz7j`).
[^metadata]: Metadatos de infocapa:layer_deforestacion_2019_38hz7j en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2019_38hz7j/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deforestacion_2019_38hz7j/datapackage.json`).
