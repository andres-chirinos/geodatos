---
type: "Dataset"
title: "layer_puentes_5dsd2"
description: "Capa vectorial infocapa:layer_puentes_5dsd2 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_puentes_5dsd2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_puentes_5dsd2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_puentes_5dsd2/metadata.json"
    title: "Metadatos de infocapa:layer_puentes_5dsd2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_puentes_5dsd2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_puentes_5dsd2"
    alt_label:
      - "infocapa:layer_puentes_5dsd2"
      - "geodatosbolivia_minplanifica_infocapa_layer_puentes_5dsd2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_puentes_5dsd2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 76614
      sha256: "2676d338075be4cdc49b6c7bb39e2cd9c2b7a4c787e5d7e7222670f2c400fdb4"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_puentes_5dsd2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 315859
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_puentes_5dsd2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37771
      sha256: "87cf8d0145e4a2597e27cb1b0ba4d1496cc50521c5569cf096b0861a83c0330d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_puentes_5dsd2/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_puentes_5dsd2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_puentes_5dsd2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.321308, -22.717877, -58.431045, -10.962055]
---

# layer_puentes_5dsd2

Capa vectorial infocapa:layer_puentes_5dsd2 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_puentes_5dsd2`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_puentes_5dsd2`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_puentes_5dsd2)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 816
- **Extensión WGS84:** `[-69.321308, -22.717877, -58.431045, -10.962055]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_puentes_5dsd2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_puentes_5dsd2) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_puentes_5dsd2`).
[^metadata]: Metadatos de infocapa:layer_puentes_5dsd2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_puentes_5dsd2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_puentes_5dsd2/datapackage.json`).
