---
type: "Dataset"
title: "layer_regiones_cxbwif"
description: "Capa vectorial infospie:layer_regiones_cxbwif de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_regiones_cxbwif"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_regiones_cxbwif)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_regiones_cxbwif/metadata.json"
    title: "Metadatos de infospie:layer_regiones_cxbwif en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_regiones_cxbwif/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_regiones_cxbwif"
    alt_label:
      - "infospie:layer_regiones_cxbwif"
      - "geodatosbolivia_minplanifica_infospie_layer_regiones_cxbwif"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_regiones_cxbwif/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7864527
      sha256: "1475684a966406cbb9a4ce5624eebef262c96541133c748f7c5d8f882a904d4f"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_regiones_cxbwif/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26774434
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_regiones_cxbwif/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2083129
      sha256: "893e67d332ef374fc52c5b4f832894d148871affda24fdbcd158ac524b25e349"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_regiones_cxbwif/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_regiones_cxbwif/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_regiones_cxbwif/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# layer_regiones_cxbwif

Capa vectorial infospie:layer_regiones_cxbwif de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_regiones_cxbwif`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_regiones_cxbwif`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_regiones_cxbwif)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5242
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_regiones_cxbwif/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_regiones_cxbwif) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_regiones_cxbwif`).
[^metadata]: Metadatos de infospie:layer_regiones_cxbwif en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_regiones_cxbwif/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_regiones_cxbwif/datapackage.json`).
