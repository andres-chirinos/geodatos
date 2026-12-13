---
type: "Dataset"
title: "layer_sdgfdhf_wwb7v"
description: "Capa vectorial infocapa:layer_sdgfdhf_wwb7v de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sdgfdhf_wwb7v"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_sdgfdhf_wwb7v)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdgfdhf_wwb7v/metadata.json"
    title: "Metadatos de infocapa:layer_sdgfdhf_wwb7v en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdgfdhf_wwb7v/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_sdgfdhf_wwb7v"
    alt_label:
      - "infocapa:layer_sdgfdhf_wwb7v"
      - "geodatosbolivia_minplanifica_infocapa_layer_sdgfdhf_wwb7v"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sdgfdhf_wwb7v/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1275687
      sha256: "4a6a1faa77f521967abb009eb936003040d48fe4d41e1c7df365923602177029"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sdgfdhf_wwb7v/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6859309
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_sdgfdhf_wwb7v/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 494508
      sha256: "b1adc829607124891505b5e5628bf9e51f2f14274a3f7c547e6ce88cb59fce3c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdgfdhf_wwb7v/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdgfdhf_wwb7v/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdgfdhf_wwb7v/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.564322, -9.834184]
---

# layer_sdgfdhf_wwb7v

Capa vectorial infocapa:layer_sdgfdhf_wwb7v de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_sdgfdhf_wwb7v`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_sdgfdhf_wwb7v`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sdgfdhf_wwb7v)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19419
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.564322, -9.834184]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdgfdhf_wwb7v/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_sdgfdhf_wwb7v) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_sdgfdhf_wwb7v`).
[^metadata]: Metadatos de infocapa:layer_sdgfdhf_wwb7v en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdgfdhf_wwb7v/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_sdgfdhf_wwb7v/datapackage.json`).
