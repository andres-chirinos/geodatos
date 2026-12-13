---
type: "Dataset"
title: "mgr_puntosencuentro"
description: "Capa vectorial sit:mgr_puntosencuentro de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mgr_puntosencuentro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_mgr_puntosencuentro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_puntosencuentro/metadata.json"
    title: "Metadatos de sit:mgr_puntosencuentro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_puntosencuentro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mgr_puntosencuentro"
    alt_label:
      - "sit:mgr_puntosencuentro"
      - "geodatosbolivia_lapaz_sit_sit_mgr_puntosencuentro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_mgr_puntosencuentro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10558
      sha256: "0b224faac1073016bfd0dc938b440536907521eae0bb82d2102a49dfc18f4cee"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_mgr_puntosencuentro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23364
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_mgr_puntosencuentro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27687
      sha256: "727fe7bf31e958f0c54518384e5cfe16345a176982571f1619ec26f2efb48e86"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_puntosencuentro/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_puntosencuentro/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_puntosencuentro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.164199, -16.566372, -68.046319, -16.447224]
---

# mgr_puntosencuentro

Capa vectorial sit:mgr_puntosencuentro de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:mgr_puntosencuentro`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_mgr_puntosencuentro`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mgr_puntosencuentro)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-68.164199, -16.566372, -68.046319, -16.447224]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_puntosencuentro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_mgr_puntosencuentro) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_mgr_puntosencuentro`).
[^metadata]: Metadatos de sit:mgr_puntosencuentro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_puntosencuentro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_mgr_puntosencuentro/datapackage.json`).
