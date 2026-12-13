---
type: "Dataset"
title: "layer_cuenca_choqueyapu_xdbtag"
description: "Capa vectorial infocapa:layer_cuenca_choqueyapu_xdbtag de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_cuenca_choqueyapu_xdbtag"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_cuenca_choqueyapu_xdbtag)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuenca_choqueyapu_xdbtag/metadata.json"
    title: "Metadatos de infocapa:layer_cuenca_choqueyapu_xdbtag en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuenca_choqueyapu_xdbtag/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_cuenca_choqueyapu_xdbtag"
    alt_label:
      - "infocapa:layer_cuenca_choqueyapu_xdbtag"
      - "geodatosbolivia_minplanifica_infocapa_layer_cuenca_choqueyapu_xdbtag"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_cuenca_choqueyapu_xdbtag/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12973
      sha256: "92f61ced5f2bb53ba3b0e647126b9bea4f77a869bd2777780a77b31ff6e31a03"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_cuenca_choqueyapu_xdbtag/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 106416
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_cuenca_choqueyapu_xdbtag/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32508
      sha256: "db95883ad4b41b9a9b46ff5f5000240a0f018bd422b6c3bd5da5d0ffd2b995c6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuenca_choqueyapu_xdbtag/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuenca_choqueyapu_xdbtag/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuenca_choqueyapu_xdbtag/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.191667, -16.835, -67.6625, -16.264167]
---

# layer_cuenca_choqueyapu_xdbtag

Capa vectorial infocapa:layer_cuenca_choqueyapu_xdbtag de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_cuenca_choqueyapu_xdbtag`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_cuenca_choqueyapu_xdbtag`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_cuenca_choqueyapu_xdbtag)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.191667, -16.835, -67.6625, -16.264167]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuenca_choqueyapu_xdbtag/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_cuenca_choqueyapu_xdbtag) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_cuenca_choqueyapu_xdbtag`).
[^metadata]: Metadatos de infocapa:layer_cuenca_choqueyapu_xdbtag en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuenca_choqueyapu_xdbtag/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_cuenca_choqueyapu_xdbtag/datapackage.json`).
