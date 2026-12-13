---
type: "Dataset"
title: "Catastro vias"
description: "Catastro vias fuera de linea"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_vias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_catastro_vias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_vias/metadata.json"
    title: "Metadatos de catastro:vias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_vias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Catastro vias"
    alt_label:
      - "catastro:vias"
      - "geodatosbolivia_lapaz_sit_catastro_vias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_vias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 496631
      sha256: "595cdf6721350c2fbe43aa0dbd718bc6b9f7ee00ebb9ac7409a334ae8968ef24"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_vias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2811250
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_catastro_vias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 208628
      sha256: "ffaecf92ca6c887985bc455fe40ecbd8e0b63b028287c30b30aafd4f0b6b2d13"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_vias/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_vias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_vias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170681, -16.601502, -67.98538, -16.045082]
---

# Catastro vias

Catastro vias fuera de linea

## Ficha técnica

- **Capa original:** `catastro:vias`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_catastro_vias`](https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_vias)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.170681, -16.601502, -67.98538, -16.045082]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_vias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_catastro_vias) (`https://archive.org/details/geodatosbolivia_lapaz_sit_catastro_vias`).
[^metadata]: Metadatos de catastro:vias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_vias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/catastro_vias/datapackage.json`).
