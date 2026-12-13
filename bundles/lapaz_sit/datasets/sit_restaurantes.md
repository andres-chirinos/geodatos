---
type: "Dataset"
title: "Restaurantes"
description: "Capa vectorial sit:restaurantes de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_restaurantes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_restaurantes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_restaurantes/metadata.json"
    title: "Metadatos de sit:restaurantes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_restaurantes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Restaurantes"
    alt_label:
      - "sit:restaurantes"
      - "geodatosbolivia_lapaz_sit_sit_restaurantes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_restaurantes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 261135
      sha256: "56e30f8c3bef4c7f2c9f497e120fb443c684b7c3ab199a4f8413c0b4914c90dc"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_restaurantes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1940079
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_restaurantes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 66509
      sha256: "c3221696597fd3df370b468c19dca7c499e79e2ba28ea41078af61fea723d7e1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_restaurantes/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_restaurantes/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_restaurantes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.162922, -16.600274, -68.036551, -16.127896]
---

# Restaurantes

Capa vectorial sit:restaurantes de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:restaurantes`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_restaurantes`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_restaurantes)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2747
- **Extensión WGS84:** `[-68.162922, -16.600274, -68.036551, -16.127896]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_restaurantes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_restaurantes) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_restaurantes`).
[^metadata]: Metadatos de sit:restaurantes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_restaurantes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_restaurantes/datapackage.json`).
