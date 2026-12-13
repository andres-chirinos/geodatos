---
type: "Dataset"
title: "Permisos construcción"
description: "Permisos de construcción"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_permisosconstruccion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_permisosconstruccion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_permisosconstruccion/metadata.json"
    title: "Metadatos de sit:permisosconstruccion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_permisosconstruccion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Permisos construcción"
    alt_label:
      - "sit:permisosconstruccion"
      - "geodatosbolivia_lapaz_sit_sit_permisosconstruccion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_permisosconstruccion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 330741
      sha256: "be144b3102fcd8521a1dabe5b2bc4b012793bd7fa40f5ca006b0e6b61a217b48"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_permisosconstruccion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5160924
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_permisosconstruccion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 100846
      sha256: "bc7a912c76d2f94a7b019ed9340b1a00c7d60da7b196bcda0ae1d069684571ca"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_permisosconstruccion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_permisosconstruccion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_permisosconstruccion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170339, -16.569908, -68.03134, -16.441255]
---

# Permisos construcción

Permisos de construcción

## Ficha técnica

- **Capa original:** `sit:permisosconstruccion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_permisosconstruccion`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_permisosconstruccion)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.170339, -16.569908, -68.03134, -16.441255]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_permisosconstruccion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_permisosconstruccion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_permisosconstruccion`).
[^metadata]: Metadatos de sit:permisosconstruccion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_permisosconstruccion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_permisosconstruccion/datapackage.json`).
