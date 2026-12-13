---
type: "Dataset"
title: "layer_deficit_de_electricidad_en_obdag"
description: "Capa vectorial infocapa:layer_deficit_de_electricidad_en_obdag de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deficit_de_electricidad_en_obdag"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_deficit_de_electricidad_en_obdag)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deficit_de_electricidad_en_obdag/metadata.json"
    title: "Metadatos de infocapa:layer_deficit_de_electricidad_en_obdag en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deficit_de_electricidad_en_obdag/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_deficit_de_electricidad_en_obdag"
    alt_label:
      - "infocapa:layer_deficit_de_electricidad_en_obdag"
      - "geodatosbolivia_minplanifica_infocapa_layer_deficit_de_electricidad_en_obdag"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deficit_de_electricidad_en_obdag/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 858875
      sha256: "e65ebde2ab9fcb510f912254e8faf86e05247a65ca82309e9bf3215aa3aa335b"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deficit_de_electricidad_en_obdag/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2375108
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_deficit_de_electricidad_en_obdag/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 280588
      sha256: "8b61823c33cf84ecbb50b81e650c762f7659f9cd00fca0570a4ed08f27741c41"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deficit_de_electricidad_en_obdag/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deficit_de_electricidad_en_obdag/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deficit_de_electricidad_en_obdag/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.291933, -17.391312, -63.214621, -17.29115]
---

# layer_deficit_de_electricidad_en_obdag

Capa vectorial infocapa:layer_deficit_de_electricidad_en_obdag de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_deficit_de_electricidad_en_obdag`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_deficit_de_electricidad_en_obdag`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deficit_de_electricidad_en_obdag)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1940
- **Extensión WGS84:** `[-63.291933, -17.391312, -63.214621, -17.29115]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deficit_de_electricidad_en_obdag/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_deficit_de_electricidad_en_obdag) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_deficit_de_electricidad_en_obdag`).
[^metadata]: Metadatos de infocapa:layer_deficit_de_electricidad_en_obdag en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deficit_de_electricidad_en_obdag/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_deficit_de_electricidad_en_obdag/datapackage.json`).
