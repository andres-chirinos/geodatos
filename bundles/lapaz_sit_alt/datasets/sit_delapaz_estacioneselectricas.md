---
type: "Dataset"
title: "Estaciones Electricas DE LA PAZ"
description: "Capa vectorial sit:delapaz_estacioneselectricas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_delapaz_estacioneselectricas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_delapaz_estacioneselectricas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_delapaz_estacioneselectricas/metadata.json"
    title: "Metadatos de sit:delapaz_estacioneselectricas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_delapaz_estacioneselectricas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones Electricas DE LA PAZ"
    alt_label:
      - "sit:delapaz_estacioneselectricas"
      - "geodatosbolivia_lapaz_sit_alt_sit_delapaz_estacioneselectricas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_delapaz_estacioneselectricas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 54496
      sha256: "2fe5358bf5c358c3d21868ebd237cba99b8707a665b9b13359f4bdd6c6622ed2"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_delapaz_estacioneselectricas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 298003
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_delapaz_estacioneselectricas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38430
      sha256: "75dae68bc46764f36c8f8fd35a9139e69b5f95dae2eb0464db34d9619e72ae70"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_delapaz_estacioneselectricas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_delapaz_estacioneselectricas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_delapaz_estacioneselectricas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034611, -17.173553, -67.317024, -14.335721]
---

# Estaciones Electricas DE LA PAZ

Capa vectorial sit:delapaz_estacioneselectricas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:delapaz_estacioneselectricas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_delapaz_estacioneselectricas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_delapaz_estacioneselectricas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1429
- **Extensión WGS84:** `[-69.034611, -17.173553, -67.317024, -14.335721]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_delapaz_estacioneselectricas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_delapaz_estacioneselectricas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_delapaz_estacioneselectricas`).
[^metadata]: Metadatos de sit:delapaz_estacioneselectricas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_delapaz_estacioneselectricas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_delapaz_estacioneselectricas/datapackage.json`).
