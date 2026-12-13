---
type: "Dataset"
title: "Espacio Natural de Conservación (ENC) del Agua en el Distrito Rural de Hampaturi - GAM La Paz"
description: "Información geográfica del Espacio Natural de Conservación (ENC) del Agua en el Distrito Rural de Hampaturi, creado a través de la Ley Municipal Autonómica No. 127 de fecha 19 de mayo de 2015; con el objetivo de optimizar la gestión del recurso hídrico, conservación del patrimonio natural y las fun…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_enc_2015"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_enc_2015)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_enc_2015/metadata.json"
    title: "Metadatos de geonode:mmaya_enc_2015 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_enc_2015/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Espacio Natural de Conservación (ENC) del Agua en el Distrito Rural de Hampaturi - GAM La Paz"
    alt_label:
      - "geonode:mmaya_enc_2015"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_enc_2015"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_enc_2015/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 273387
      sha256: "46c3d180281bfdf736d7e726a0975c5e1d895e8db63a2cd3effb5a1efff6cc9c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_enc_2015/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 584347
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_enc_2015/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47555
      sha256: "7ed176947e15767149f4895cf81889c00bb19f5ce18c2ad4c729af3de95191d0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_enc_2015/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_enc_2015/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_enc_2015/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.157843, -16.455905, -67.932634, -16.262527]
---

# Espacio Natural de Conservación (ENC) del Agua en el Distrito Rural de Hampaturi - GAM La Paz

Información geográfica del Espacio Natural de Conservación (ENC) del Agua en el Distrito Rural de Hampaturi, creado a través de la Ley Municipal Autonómica No. 127 de fecha 19 de mayo de 2015; con el objetivo de optimizar la gestión del recurso hídrico, conservación del patrimonio natural y las funciones eco-sistémicas, manteniendo los procesos ecológicos necesarios para su preservación, en beneficio de la población del Municipio de La Paz.

## Ficha técnica

- **Capa original:** `geonode:mmaya_enc_2015`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_enc_2015`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_enc_2015)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.157843, -16.455905, -67.932634, -16.262527]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_enc_2015/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_enc_2015) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_enc_2015`).
[^metadata]: Metadatos de geonode:mmaya_enc_2015 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_enc_2015/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_enc_2015/datapackage.json`).
