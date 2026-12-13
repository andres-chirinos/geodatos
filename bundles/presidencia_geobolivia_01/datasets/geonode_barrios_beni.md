---
type: "Dataset"
title: "Localización de Barrios Departamento del Beni, Bolivia 2018"
description: "El mapa muestra los barrios de 5 principales poblaciones en el departamento de Beni: Trinidad, Reyes, Yucumo, San Ignacio de Moxos, Santa Ana de Yacuma, información obtenida del geoportal del Viceministerio de Electricidad y Energías Alternativas, dato de la Empresa Nacional de Electrificación (END…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_barrios_beni"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_barrios_beni)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_barrios_beni/metadata.json"
    title: "Metadatos de geonode:barrios_beni en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_barrios_beni/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Barrios Departamento del Beni, Bolivia 2018"
    alt_label:
      - "geonode:barrios_beni"
      - "geodatosbolivia_presidencia_geobolivia_geonode_barrios_beni"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_barrios_beni/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32412
      sha256: "cfa47d8ecc0c029447c3f81311f96e85bf7d5177be1ff2a5ceabe2fe79762945"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_barrios_beni/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 107066
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_barrios_beni/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34040
      sha256: "25c4aeb8b0523a5a86c9df593214699a8e7cf8519cd7bb9c7f20c39f771888b4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_barrios_beni/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_barrios_beni/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_barrios_beni/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.349878, -15.158568, -64.843806, -13.733151]
---

# Localización de Barrios Departamento del Beni, Bolivia 2018

El mapa muestra los barrios de 5  principales poblaciones en el departamento de Beni: Trinidad, Reyes, Yucumo, San Ignacio de Moxos, Santa Ana de Yacuma, información obtenida del geoportal del Viceministerio de Electricidad y Energías Alternativas, dato de la Empresa Nacional de Electrificación (ENDE) del Beni, actualizado a noviembre del 2018.

## Ficha técnica

- **Capa original:** `geonode:barrios_beni`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_barrios_beni`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_barrios_beni)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 162
- **Extensión WGS84:** `[-67.349878, -15.158568, -64.843806, -13.733151]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_barrios_beni/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_barrios_beni) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_barrios_beni`).
[^metadata]: Metadatos de geonode:barrios_beni en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_barrios_beni/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_barrios_beni/datapackage.json`).
