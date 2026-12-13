---
type: "Dataset"
title: "SIM Credito BISA lineas"
description: "Capa vectorial sit:creditobisa_lineas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_creditobisa_lineas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_creditobisa_lineas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_creditobisa_lineas/metadata.json"
    title: "Metadatos de sit:creditobisa_lineas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_creditobisa_lineas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "SIM Credito BISA lineas"
    alt_label:
      - "sit:creditobisa_lineas"
      - "geodatosbolivia_lapaz_sit_sit_creditobisa_lineas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_creditobisa_lineas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8324
      sha256: "35cf55f481f1fcd052348eb040bbc27829bceab05b37efcc58ec0bdf521461cd"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_creditobisa_lineas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17959
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_creditobisa_lineas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23524
      sha256: "7755177d512e07cd849cfe1c1d66466d4d34d451a8097a253f12d45b1bb25f8b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_creditobisa_lineas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_creditobisa_lineas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_creditobisa_lineas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.16464, -16.522984, -68.113322, -16.458583]
---

# SIM Credito BISA lineas

Capa vectorial sit:creditobisa_lineas de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:creditobisa_lineas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_creditobisa_lineas`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_creditobisa_lineas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-68.16464, -16.522984, -68.113322, -16.458583]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_creditobisa_lineas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_creditobisa_lineas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_creditobisa_lineas`).
[^metadata]: Metadatos de sit:creditobisa_lineas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_creditobisa_lineas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_creditobisa_lineas/datapackage.json`).
