---
type: "Dataset"
title: "mgr_brigadas"
description: "Capa vectorial sit:mgr_brigadas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mgr_brigadas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_mgr_brigadas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_brigadas/metadata.json"
    title: "Metadatos de sit:mgr_brigadas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_brigadas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mgr_brigadas"
    alt_label:
      - "sit:mgr_brigadas"
      - "geodatosbolivia_lapaz_sit_sit_mgr_brigadas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_mgr_brigadas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 932695
      sha256: "67ba6a6d694686601b71b4414d216a5561363018935306e03227c6be7d406716"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_mgr_brigadas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3115470
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_mgr_brigadas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 411532
      sha256: "69b6f6ac351cccf1217fdbc73f65efbcdd82e59c4fe312009a9d83672d5679c6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_brigadas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_brigadas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_brigadas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170895, -16.555255, -68.033872, -16.430528]
---

# mgr_brigadas

Capa vectorial sit:mgr_brigadas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:mgr_brigadas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_mgr_brigadas`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mgr_brigadas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.170895, -16.555255, -68.033872, -16.430528]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_brigadas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_mgr_brigadas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mgr_brigadas`).
[^metadata]: Metadatos de sit:mgr_brigadas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_brigadas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_brigadas/datapackage.json`).
