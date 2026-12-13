---
type: "Dataset"
title: "Base_Agua_Viva_1"
description: "Capa vectorial geonode:Base_Agua_Viva_1 de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_base_agua_viva_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_base_agua_viva_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_base_agua_viva_1/metadata.json"
    title: "Metadatos de geonode:Base_Agua_Viva_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_base_agua_viva_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Base_Agua_Viva_1"
    alt_label:
      - "geonode:Base_Agua_Viva_1"
      - "geodatosbolivia_presidencia_geobolivia_geonode_base_agua_viva_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_base_agua_viva_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6309694
      sha256: "b4fcf417b41270475e8e3a04fc81ae4ad923ee4bb79259b1ce11a32303abfa9b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_base_agua_viva_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 278760422
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_base_agua_viva_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 814663
      sha256: "66203a30c725e076a6f5a084162a9edae0836397e2c6878a4078c92f8412006a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_base_agua_viva_1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_base_agua_viva_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_base_agua_viva_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.475, -22.673, -57.685, -10.111]
---

# Base_Agua_Viva_1

Capa vectorial geonode:Base_Agua_Viva_1 de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Base_Agua_Viva_1`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_base_agua_viva_1`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_base_agua_viva_1)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 216586
- **Extensión WGS84:** `[-69.475, -22.673, -57.685, -10.111]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_base_agua_viva_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_base_agua_viva_1) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_base_agua_viva_1`).
[^metadata]: Metadatos de geonode:Base_Agua_Viva_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_base_agua_viva_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_base_agua_viva_1/datapackage.json`).
