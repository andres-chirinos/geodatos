---
type: "Dataset"
title: "Levantamiento Puntos Control"
description: "Capa vectorial levantamiento:levpuntocontrol de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_levantamiento_levpuntocontrol"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_levantamiento_levpuntocontrol)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/levantamiento_levpuntocontrol/metadata.json"
    title: "Metadatos de levantamiento:levpuntocontrol en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/levantamiento_levpuntocontrol/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Levantamiento Puntos Control"
    alt_label:
      - "levantamiento:levpuntocontrol"
      - "geodatosbolivia_lapaz_sit_levantamiento_levpuntocontrol"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_levantamiento_levpuntocontrol/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 258998
      sha256: "ec18e6186ccc08b0920eb62299e44c84d7dfc4b700526f584ef3782607bb4a05"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_levantamiento_levpuntocontrol/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1799218
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_levantamiento_levpuntocontrol/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 114457
      sha256: "a9559c93c82a0484ff2f3bf9985a254502e0cacf60b92068716eb3f03c4de673"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/levantamiento_levpuntocontrol/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/levantamiento_levpuntocontrol/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/levantamiento_levpuntocontrol/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170616, -82.639754, -61.843423, -16.425193]
---

# Levantamiento Puntos Control

Capa vectorial levantamiento:levpuntocontrol de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `levantamiento:levpuntocontrol`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_levantamiento_levpuntocontrol`](https://archive.org/details/geodatosbolivia_lapaz_sit_levantamiento_levpuntocontrol)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.170616, -82.639754, -61.843423, -16.425193]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/levantamiento_levpuntocontrol/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_levantamiento_levpuntocontrol) (`https://archive.org/details/geodatosbolivia_lapaz_sit_levantamiento_levpuntocontrol`).
[^metadata]: Metadatos de levantamiento:levpuntocontrol en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/levantamiento_levpuntocontrol/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/levantamiento_levpuntocontrol/datapackage.json`).
