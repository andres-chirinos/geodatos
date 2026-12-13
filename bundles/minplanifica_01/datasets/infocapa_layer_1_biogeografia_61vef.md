---
type: "Dataset"
title: "layer_1_biogeografia_61vef"
description: "Capa vectorial infocapa:layer_1_biogeografia_61vef de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_1_biogeografia_61vef"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_1_biogeografia_61vef)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_biogeografia_61vef/metadata.json"
    title: "Metadatos de infocapa:layer_1_biogeografia_61vef en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_biogeografia_61vef/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_1_biogeografia_61vef"
    alt_label:
      - "infocapa:layer_1_biogeografia_61vef"
      - "geodatosbolivia_minplanifica_infocapa_layer_1_biogeografia_61vef"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_1_biogeografia_61vef/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8056401
      sha256: "ada099154d1968d159ae025bd507e800eed9de21d53ac8f5453ca71a8c373743"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_1_biogeografia_61vef/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27723445
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_1_biogeografia_61vef/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2027282
      sha256: "50e869da2cc023d821bd85ed347dcec3afa4dfba5d5b9946a26f9c2509c202d1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_biogeografia_61vef/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_biogeografia_61vef/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_biogeografia_61vef/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454437, -9.669631]
---

# layer_1_biogeografia_61vef

Capa vectorial infocapa:layer_1_biogeografia_61vef de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_1_biogeografia_61vef`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_1_biogeografia_61vef`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_1_biogeografia_61vef)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 697
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454437, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_biogeografia_61vef/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_1_biogeografia_61vef) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_1_biogeografia_61vef`).
[^metadata]: Metadatos de infocapa:layer_1_biogeografia_61vef en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_biogeografia_61vef/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_1_biogeografia_61vef/datapackage.json`).
