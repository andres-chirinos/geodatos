---
type: "Dataset"
title: "layer_geologia_ixzb8"
description: "Capa vectorial infocapa:layer_geologia_ixzb8 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_geologia_ixzb8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_geologia_ixzb8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_ixzb8/metadata.json"
    title: "Metadatos de infocapa:layer_geologia_ixzb8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_ixzb8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_geologia_ixzb8"
    alt_label:
      - "infocapa:layer_geologia_ixzb8"
      - "geodatosbolivia_minplanifica_infocapa_layer_geologia_ixzb8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_geologia_ixzb8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10954140
      sha256: "0dd1c59281b3d17b82b3c3635cf2371bf47ad6f77ffa0756dd4c0ea7e4c53288"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_geologia_ixzb8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 38336307
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_geologia_ixzb8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3877186
      sha256: "bf0a4f1a0b1f1c791e1a3c7daa42e30247a2f0cbdb6ad69a311a917695ec353d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_ixzb8/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_ixzb8/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_ixzb8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.668958, -22.909704, -57.458124, -9.68802]
---

# layer_geologia_ixzb8

Capa vectorial infocapa:layer_geologia_ixzb8 de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_geologia_ixzb8`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_geologia_ixzb8`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_geologia_ixzb8)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1914
- **Extensión WGS84:** `[-69.668958, -22.909704, -57.458124, -9.68802]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_ixzb8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_geologia_ixzb8) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_geologia_ixzb8`).
[^metadata]: Metadatos de infocapa:layer_geologia_ixzb8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_ixzb8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_geologia_ixzb8/datapackage.json`).
