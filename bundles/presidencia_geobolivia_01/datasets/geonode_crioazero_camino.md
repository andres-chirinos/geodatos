---
type: "Dataset"
title: "Plan Director Cuenca Río Azero - Caminos, Bolivia"
description: "El mapa muestra los diferentes tipos de caminos que existe en la cuenca del río Azero estos son: Principal o Carretero, Secundario o Vecinal, Senda, Rodera o Vereda. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioazero_camino"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crioazero_camino)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioazero_camino/metadata.json"
    title: "Metadatos de geonode:crioazero_camino en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioazero_camino/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero - Caminos, Bolivia"
    alt_label:
      - "geonode:crioazero_camino"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crioazero_camino"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioazero_camino/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1668430
      sha256: "d1f0eb0771d459269c727327d94c42b474a83d3a547304a4ce95f439a7b6e92f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioazero_camino/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3728728
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crioazero_camino/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 297898
      sha256: "5597d038043712e7a8b04e1fc166f69dfa91b3376e35c3bd259a49e7a1d5545f"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioazero_camino/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioazero_camino/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioazero_camino/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.662706, -20.106578, -63.935505, -18.973054]
---

# Plan Director Cuenca Río Azero - Caminos, Bolivia

El mapa muestra los diferentes tipos de caminos que existe en la cuenca del río Azero estos son: Principal o Carretero, Secundario o Vecinal, Senda, Rodera o Vereda. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:crioazero_camino`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crioazero_camino`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioazero_camino)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2592
- **Extensión WGS84:** `[-64.662706, -20.106578, -63.935505, -18.973054]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioazero_camino/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crioazero_camino) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crioazero_camino`).
[^metadata]: Metadatos de geonode:crioazero_camino en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioazero_camino/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crioazero_camino/datapackage.json`).
