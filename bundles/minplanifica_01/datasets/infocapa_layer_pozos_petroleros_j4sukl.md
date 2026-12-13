---
type: "Dataset"
title: "layer_pozos_petroleros_j4sukl"
description: "Capa vectorial infocapa:layer_pozos_petroleros_j4sukl de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_pozos_petroleros_j4sukl"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_pozos_petroleros_j4sukl)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pozos_petroleros_j4sukl/metadata.json"
    title: "Metadatos de infocapa:layer_pozos_petroleros_j4sukl en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pozos_petroleros_j4sukl/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_pozos_petroleros_j4sukl"
    alt_label:
      - "infocapa:layer_pozos_petroleros_j4sukl"
      - "geodatosbolivia_minplanifica_infocapa_layer_pozos_petroleros_j4sukl"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_pozos_petroleros_j4sukl/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3809
      sha256: "4287631314035c0707dff0f1125b7db5c766c77e4fe5f711e04d39f0664695c9"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_pozos_petroleros_j4sukl/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6108
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_pozos_petroleros_j4sukl/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21435
      sha256: "733ad7251b1bd302a17143aaae622a2950c5cc6a49f53ee06099469d9c03f02d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pozos_petroleros_j4sukl/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pozos_petroleros_j4sukl/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pozos_petroleros_j4sukl/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.034079, -21.959865, -63.071473, -16.866247]
---

# layer_pozos_petroleros_j4sukl

Capa vectorial infocapa:layer_pozos_petroleros_j4sukl de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_pozos_petroleros_j4sukl`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_pozos_petroleros_j4sukl`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_pozos_petroleros_j4sukl)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 21
- **Extensión WGS84:** `[-64.034079, -21.959865, -63.071473, -16.866247]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pozos_petroleros_j4sukl/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_pozos_petroleros_j4sukl) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_pozos_petroleros_j4sukl`).
[^metadata]: Metadatos de infocapa:layer_pozos_petroleros_j4sukl en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pozos_petroleros_j4sukl/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_pozos_petroleros_j4sukl/datapackage.json`).
