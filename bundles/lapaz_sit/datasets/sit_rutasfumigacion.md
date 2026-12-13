---
type: "Dataset"
title: "rutasfumigacion"
description: "Capa vectorial sit:rutasfumigacion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_rutasfumigacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_rutasfumigacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_rutasfumigacion/metadata.json"
    title: "Metadatos de sit:rutasfumigacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_rutasfumigacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "rutasfumigacion"
    alt_label:
      - "sit:rutasfumigacion"
      - "geodatosbolivia_lapaz_sit_sit_rutasfumigacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_rutasfumigacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 325365
      sha256: "f9665ff275b2c7a8744da42ae15c610909f0cfa9211f068a74af7b97f1f58059"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_rutasfumigacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 751146
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_rutasfumigacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 125342
      sha256: "f070bbd13902958cea3d45fac6ddda684a3c8df0d76557ad96b0cfd058d8ce50"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_rutasfumigacion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_rutasfumigacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_rutasfumigacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171094, -16.594877, -68.032656, -16.437864]
---

# rutasfumigacion

Capa vectorial sit:rutasfumigacion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:rutasfumigacion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_rutasfumigacion`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_rutasfumigacion)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 39
- **Extensión WGS84:** `[-68.171094, -16.594877, -68.032656, -16.437864]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_rutasfumigacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_rutasfumigacion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_rutasfumigacion`).
[^metadata]: Metadatos de sit:rutasfumigacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_rutasfumigacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_rutasfumigacion/datapackage.json`).
