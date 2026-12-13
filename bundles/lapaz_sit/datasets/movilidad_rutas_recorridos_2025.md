---
type: "Dataset"
title: "Rutas recorridos 2025"
description: "Rutas y recorridos de transporte público 2025, fuente Secretaria Municipal de Movilidad y Seguridad Ciudadana (SMMSC)"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_movilidad_rutas_recorridos_2025"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_movilidad_rutas_recorridos_2025)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_rutas_recorridos_2025/metadata.json"
    title: "Metadatos de movilidad:rutas_recorridos_2025 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_rutas_recorridos_2025/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rutas recorridos 2025"
    alt_label:
      - "movilidad:rutas_recorridos_2025"
      - "geodatosbolivia_lapaz_sit_movilidad_rutas_recorridos_2025"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_movilidad_rutas_recorridos_2025/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1468022
      sha256: "427a3ab9cc92e2d782908174242721ebfbae38e5f7252a81063a08fa35b517d7"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_movilidad_rutas_recorridos_2025/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11212757
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_movilidad_rutas_recorridos_2025/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 952851
      sha256: "ee931a3d74367c93c960a332baf10631fd0233ffe5f0da6d15de23235b60e129"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_rutas_recorridos_2025/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_rutas_recorridos_2025/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_rutas_recorridos_2025/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170962, -16.606912, -68.024254, -16.336446]
---

# Rutas recorridos 2025

Rutas y recorridos de transporte público 2025, fuente Secretaria Municipal de Movilidad y Seguridad Ciudadana (SMMSC)

## Ficha técnica

- **Capa original:** `movilidad:rutas_recorridos_2025`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_movilidad_rutas_recorridos_2025`](https://archive.org/details/geodatosbolivia_lapaz_sit_movilidad_rutas_recorridos_2025)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 979
- **Extensión WGS84:** `[-68.170962, -16.606912, -68.024254, -16.336446]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_rutas_recorridos_2025/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_movilidad_rutas_recorridos_2025) (`https://archive.org/details/geodatosbolivia_lapaz_sit_movilidad_rutas_recorridos_2025`).
[^metadata]: Metadatos de movilidad:rutas_recorridos_2025 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_rutas_recorridos_2025/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_rutas_recorridos_2025/datapackage.json`).
