---
type: "Dataset"
title: "layer_pobreza_77dlm"
description: "Capa vectorial infocapa:layer_pobreza_77dlm de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_pobreza_77dlm"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_pobreza_77dlm)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pobreza_77dlm/metadata.json"
    title: "Metadatos de infocapa:layer_pobreza_77dlm en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pobreza_77dlm/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_pobreza_77dlm"
    alt_label:
      - "infocapa:layer_pobreza_77dlm"
      - "geodatosbolivia_minplanifica_infocapa_layer_pobreza_77dlm"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_pobreza_77dlm/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10967748
      sha256: "439f198c1c535eb4c543faed937854f490633b1aa380b469b3e67835407964ec"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_pobreza_77dlm/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 56521067
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_pobreza_77dlm/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3890682
      sha256: "aa69ec336110ba14c1c9fb2ce03ffeb0c83ad5331db5d27e00056c1eed3975a1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pobreza_77dlm/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pobreza_77dlm/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pobreza_77dlm/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643693, -22.906568, -57.454693, -9.670568]
---

# layer_pobreza_77dlm

Capa vectorial infocapa:layer_pobreza_77dlm de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_pobreza_77dlm`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_pobreza_77dlm`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_pobreza_77dlm)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1357
- **Extensión WGS84:** `[-69.643693, -22.906568, -57.454693, -9.670568]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pobreza_77dlm/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_pobreza_77dlm) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_pobreza_77dlm`).
[^metadata]: Metadatos de infocapa:layer_pobreza_77dlm en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pobreza_77dlm/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pobreza_77dlm/datapackage.json`).
