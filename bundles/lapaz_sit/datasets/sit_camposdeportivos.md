---
type: "Dataset"
title: "Campos Deportivos"
description: "Capa vectorial sit:camposdeportivos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_camposdeportivos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_camposdeportivos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_camposdeportivos/metadata.json"
    title: "Metadatos de sit:camposdeportivos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_camposdeportivos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Campos Deportivos"
    alt_label:
      - "sit:camposdeportivos"
      - "geodatosbolivia_lapaz_sit_sit_camposdeportivos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_camposdeportivos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 39989
      sha256: "8f67d48488d05c52f0503000eda50ed9282a17a9b1144c5e8bcfe3f0f893f646"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_camposdeportivos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 269245
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_camposdeportivos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32541
      sha256: "257b5567fda5324a3aaf5825b326a8de29b3f1523fed63acb645d6412e3fa7df"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_camposdeportivos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_camposdeportivos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_camposdeportivos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169355, -16.59078, -67.656437, -15.667353]
---

# Campos Deportivos

Capa vectorial sit:camposdeportivos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:camposdeportivos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_camposdeportivos`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_camposdeportivos)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 492
- **Extensión WGS84:** `[-68.169355, -16.59078, -67.656437, -15.667353]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_camposdeportivos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_camposdeportivos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_camposdeportivos`).
[^metadata]: Metadatos de sit:camposdeportivos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_camposdeportivos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_camposdeportivos/datapackage.json`).
