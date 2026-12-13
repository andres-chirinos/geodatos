---
type: "Dataset"
title: "mgr_resumen_zonas"
description: "Capa vectorial sit:mgr_zonas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mgr_zonas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_mgr_zonas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_zonas/metadata.json"
    title: "Metadatos de sit:mgr_zonas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_zonas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mgr_resumen_zonas"
    alt_label:
      - "sit:mgr_zonas"
      - "geodatosbolivia_lapaz_sit_sit_mgr_zonas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_mgr_zonas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 250226
      sha256: "f81188b3f16834c3dc1fcced904bdeb4e4c8528b1d72fb7c7f2e763f95d06f13"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_mgr_zonas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 664101
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_mgr_zonas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 87830
      sha256: "a22543e5e59281d5393b35242a6eef9548b0661fc738d763bcda6d451cffa30f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_zonas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_zonas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_zonas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.231005, -16.586598, -67.840585, -15.93659]
---

# mgr_resumen_zonas

Capa vectorial sit:mgr_zonas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:mgr_zonas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_mgr_zonas`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mgr_zonas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 153
- **Extensión WGS84:** `[-68.231005, -16.586598, -67.840585, -15.93659]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_zonas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_mgr_zonas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mgr_zonas`).
[^metadata]: Metadatos de sit:mgr_zonas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_zonas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_zonas/datapackage.json`).
