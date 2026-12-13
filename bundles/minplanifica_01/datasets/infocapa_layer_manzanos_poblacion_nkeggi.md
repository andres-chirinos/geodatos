---
type: "Dataset"
title: "layer_manzanos_poblacion_nkeggi"
description: "Capa vectorial infocapa:layer_manzanos_poblacion_nkeggi de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_manzanos_poblacion_nkeggi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_manzanos_poblacion_nkeggi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_manzanos_poblacion_nkeggi/metadata.json"
    title: "Metadatos de infocapa:layer_manzanos_poblacion_nkeggi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_manzanos_poblacion_nkeggi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_manzanos_poblacion_nkeggi"
    alt_label:
      - "infocapa:layer_manzanos_poblacion_nkeggi"
      - "geodatosbolivia_minplanifica_infocapa_layer_manzanos_poblacion_nkeggi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_manzanos_poblacion_nkeggi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 60716833
      sha256: "850d97e8cb06119937235895f35aae3a13b6c5b303a5fbe4d0f5713346d2d5d2"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_manzanos_poblacion_nkeggi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 224073516
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infocapa_layer_manzanos_poblacion_nkeggi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 11671910
      sha256: "0b3449069a27b4913db6380dd4b24e523dee6f6c23c3fdf37f3b8938ad831675"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_manzanos_poblacion_nkeggi/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_manzanos_poblacion_nkeggi/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_manzanos_poblacion_nkeggi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.488982, -22.853756, -57.700112, -10.05575]
---

# layer_manzanos_poblacion_nkeggi

Capa vectorial infocapa:layer_manzanos_poblacion_nkeggi de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infocapa:layer_manzanos_poblacion_nkeggi`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infocapa_layer_manzanos_poblacion_nkeggi`](https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_manzanos_poblacion_nkeggi)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 187357
- **Extensión WGS84:** `[-69.488982, -22.853756, -57.700112, -10.05575]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_manzanos_poblacion_nkeggi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infocapa_layer_manzanos_poblacion_nkeggi) (`https://archive.org/details/geodatosbolivia_minplanifica_infocapa_layer_manzanos_poblacion_nkeggi`).
[^metadata]: Metadatos de infocapa:layer_manzanos_poblacion_nkeggi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_manzanos_poblacion_nkeggi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infocapa_layer_manzanos_poblacion_nkeggi/datapackage.json`).
