---
type: "Dataset"
title: "Lotes catastro según estados"
description: "Capa vectorial catastro:lotesestados de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_lotesestados"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_catastro_lotesestados)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotesestados/metadata.json"
    title: "Metadatos de catastro:lotesestados en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotesestados/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-21T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Lotes catastro según estados"
    alt_label:
      - "catastro:lotesestados"
      - "geodatosbolivia_lapaz_sit_catastro_lotesestados"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_lotesestados/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1031407
      sha256: "f02c598da044232251e05148b28998bc39d7aa39493574bb9d0bbfc3887855a3"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_lotesestados/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4648854
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_lotesestados/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 385300
      sha256: "ec59ab13862b3304be332d6e18c567a8ffbb6e7cad17386a8c1daa10195ed0a7"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotesestados/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotesestados/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotesestados/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17067, -16.603259, -68.013741, -16.27545]
---

# Lotes catastro según estados

Capa vectorial catastro:lotesestados de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:lotesestados`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_catastro_lotesestados`](https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_lotesestados)[^archive]
- **Fecha de archivado:** `2026-09-21`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.17067, -16.603259, -68.013741, -16.27545]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotesestados/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_catastro_lotesestados) (`https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_lotesestados`).
[^metadata]: Metadatos de catastro:lotesestados en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotesestados/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_lotesestados/datapackage.json`).
