---
type: "Dataset"
title: "InstitucionalGAMLP"
description: "Capa vectorial sit:institucional de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_institucional"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_institucional)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_institucional/metadata.json"
    title: "Metadatos de sit:institucional en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_institucional/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "InstitucionalGAMLP"
    alt_label:
      - "sit:institucional"
      - "geodatosbolivia_lapaz_sit_sit_institucional"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_institucional/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3651
      sha256: "cb95b6d8e76aa9d79e742adbce752d1267df5e3843056fa7f582105a31218d89"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_institucional/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3477
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_institucional/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19062
      sha256: "438242f18e1291044328d565ef5763b8058a9deb12b521d1cc668a3d2ec60223"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_institucional/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_institucional/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_institucional/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.144163, -16.570518, -68.084169, -16.472522]
---

# InstitucionalGAMLP

Capa vectorial sit:institucional de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:institucional`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_institucional`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_institucional)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.144163, -16.570518, -68.084169, -16.472522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_institucional/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_institucional) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_institucional`).
[^metadata]: Metadatos de sit:institucional en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_institucional/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_institucional/datapackage.json`).
