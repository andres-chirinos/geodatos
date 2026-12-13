---
type: "Dataset"
title: "layer_fisiografia_il5ys"
description: "Capa vectorial infocapa:layer_fisiografia_il5ys de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_fisiografia_il5ys"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_fisiografia_il5ys)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_il5ys/metadata.json"
    title: "Metadatos de infocapa:layer_fisiografia_il5ys en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_il5ys/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_fisiografia_il5ys"
    alt_label:
      - "infocapa:layer_fisiografia_il5ys"
      - "geodatosbolivia_minplanifica_infocapa_layer_fisiografia_il5ys"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_fisiografia_il5ys/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15520381
      sha256: "3ac13fcb301b38b19a67aafc756c406a6daf6bb428cad17bebb9e3712cfdd74f"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_fisiografia_il5ys/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 55106908
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_fisiografia_il5ys/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5707943
      sha256: "f38c79cbe5c6b51bc26428e5db3bcb7eaf917a40090bc82752631f30551100a4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_il5ys/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_il5ys/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_il5ys/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.90803, -57.452092, -9.654608]
---

# layer_fisiografia_il5ys

Capa vectorial infocapa:layer_fisiografia_il5ys de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_fisiografia_il5ys`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_fisiografia_il5ys`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_fisiografia_il5ys)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2705
- **Extensión WGS84:** `[-69.640508, -22.90803, -57.452092, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_il5ys/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_fisiografia_il5ys) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_fisiografia_il5ys`).
[^metadata]: Metadatos de infocapa:layer_fisiografia_il5ys en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_il5ys/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_fisiografia_il5ys/datapackage.json`).
