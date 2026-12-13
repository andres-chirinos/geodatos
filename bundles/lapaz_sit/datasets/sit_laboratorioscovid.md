---
type: "Dataset"
title: "Laboratorios Covid"
description: "Capa vectorial sit:laboratorioscovid de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_laboratorioscovid"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_laboratorioscovid)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_laboratorioscovid/metadata.json"
    title: "Metadatos de sit:laboratorioscovid en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_laboratorioscovid/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Laboratorios Covid"
    alt_label:
      - "sit:laboratorioscovid"
      - "geodatosbolivia_lapaz_sit_sit_laboratorioscovid"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_laboratorioscovid/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8930
      sha256: "8aee9d0eaeb5c0e364ee58c7fbb1565a1194ef431ae094ed67f68f008f816c7c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_laboratorioscovid/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24317
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_laboratorioscovid/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20824
      sha256: "93f9228ae8948af7452b522e90d43371ef3b9b26ca45cd0646f5c6643eb57b0d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_laboratorioscovid/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_laboratorioscovid/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_laboratorioscovid/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.210937, -16.557502, -68.048788, -16.473797]
---

# Laboratorios Covid

Capa vectorial sit:laboratorioscovid de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:laboratorioscovid`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_laboratorioscovid`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_laboratorioscovid)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 59
- **Extensión WGS84:** `[-68.210937, -16.557502, -68.048788, -16.473797]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_laboratorioscovid/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_laboratorioscovid) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_laboratorioscovid`).
[^metadata]: Metadatos de sit:laboratorioscovid en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_laboratorioscovid/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_laboratorioscovid/datapackage.json`).
