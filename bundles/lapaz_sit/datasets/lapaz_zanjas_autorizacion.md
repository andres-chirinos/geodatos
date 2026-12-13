---
type: "Dataset"
title: "_geo_autorizacion"
description: "Capa vectorial lapaz:zanjas_autorizacion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_zanjas_autorizacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_zanjas_autorizacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_zanjas_autorizacion/metadata.json"
    title: "Metadatos de lapaz:zanjas_autorizacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_zanjas_autorizacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "_geo_autorizacion"
    alt_label:
      - "lapaz:zanjas_autorizacion"
      - "geodatosbolivia_lapaz_sit_lapaz_zanjas_autorizacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_zanjas_autorizacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 908423
      sha256: "d28e01bacf34129981fd07834a61a49bcbb7ca3e57452667208802016807e7ce"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_zanjas_autorizacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9360065
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_zanjas_autorizacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 291472
      sha256: "2366331abbad28a12b7b6b6b70c8e8b18d6c693c1ed99faab233dc0cce952284"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_zanjas_autorizacion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_zanjas_autorizacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_zanjas_autorizacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.211717, -16.600468, -67.989151, -16.430615]
---

# _geo_autorizacion

Capa vectorial lapaz:zanjas_autorizacion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:zanjas_autorizacion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_zanjas_autorizacion`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_zanjas_autorizacion)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.211717, -16.600468, -67.989151, -16.430615]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_zanjas_autorizacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_zanjas_autorizacion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_zanjas_autorizacion`).
[^metadata]: Metadatos de lapaz:zanjas_autorizacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_zanjas_autorizacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_zanjas_autorizacion/datapackage.json`).
