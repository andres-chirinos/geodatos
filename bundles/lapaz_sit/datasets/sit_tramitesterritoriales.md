---
type: "Dataset"
title: "Tramites territoriales"
description: "Capa vectorial sit:tramitesterritoriales de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_tramitesterritoriales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_tramitesterritoriales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_tramitesterritoriales/metadata.json"
    title: "Metadatos de sit:tramitesterritoriales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_tramitesterritoriales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tramites territoriales"
    alt_label:
      - "sit:tramitesterritoriales"
      - "geodatosbolivia_lapaz_sit_sit_tramitesterritoriales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_tramitesterritoriales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 272647
      sha256: "53028c6ed8f0d9135a0c24b76f0dc4112fb63b92ff05550b5d2c1d5058cf7896"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_tramitesterritoriales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4601998
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_tramitesterritoriales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 101108
      sha256: "4321e2ad59c8a24954266a4407eda190ca0e6e9af1a3da943af13e3e947e7144"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_tramitesterritoriales/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_tramitesterritoriales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_tramitesterritoriales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170339, -16.569908, -68.03134, -16.441255]
---

# Tramites territoriales

Capa vectorial sit:tramitesterritoriales de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:tramitesterritoriales`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_tramitesterritoriales`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_tramitesterritoriales)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.170339, -16.569908, -68.03134, -16.441255]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_tramitesterritoriales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_tramitesterritoriales) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_tramitesterritoriales`).
[^metadata]: Metadatos de sit:tramitesterritoriales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_tramitesterritoriales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_tramitesterritoriales/datapackage.json`).
