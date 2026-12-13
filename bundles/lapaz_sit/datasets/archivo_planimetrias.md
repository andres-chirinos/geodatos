---
type: "Dataset"
title: "Planimetrias"
description: "Planimetrias fuera de linea"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_archivo_planimetrias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_archivo_planimetrias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/archivo_planimetrias/metadata.json"
    title: "Metadatos de archivo:planimetrias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/archivo_planimetrias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Planimetrias"
    alt_label:
      - "archivo:planimetrias"
      - "geodatosbolivia_lapaz_sit_archivo_planimetrias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_archivo_planimetrias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2443472
      sha256: "6a98787bbba691082b1e8177248779dd20555dd2dbbce1ad030e7e94d203bf56"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_archivo_planimetrias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8278569
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_archivo_planimetrias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 387085
      sha256: "39f848a4cbbb4fe611c3438e43c4f012c099cf0680313365536a634350c376e7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/archivo_planimetrias/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/archivo_planimetrias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/archivo_planimetrias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171093, -16.645158, -68.018836, -16.430427]
---

# Planimetrias

Planimetrias fuera de linea

## Ficha técnica

- **Capa original:** `archivo:planimetrias`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_archivo_planimetrias`](https://archive.org/details/geodatosbolivia_lapaz_sit_archivo_planimetrias)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 662
- **Extensión WGS84:** `[-68.171093, -16.645158, -68.018836, -16.430427]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/archivo_planimetrias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_archivo_planimetrias) (`https://archive.org/details/geodatosbolivia_lapaz_sit_archivo_planimetrias`).
[^metadata]: Metadatos de archivo:planimetrias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/archivo_planimetrias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/archivo_planimetrias/datapackage.json`).
