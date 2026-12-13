---
type: "Dataset"
title: "Puntos Dia del Peaton"
description: "Capa vectorial sit:puntosdiapeaton de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_puntosdiapeaton"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_puntosdiapeaton)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_puntosdiapeaton/metadata.json"
    title: "Metadatos de sit:puntosdiapeaton en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_puntosdiapeaton/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puntos Dia del Peaton"
    alt_label:
      - "sit:puntosdiapeaton"
      - "geodatosbolivia_lapaz_sit_sit_puntosdiapeaton"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_puntosdiapeaton/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3585
      sha256: "f2eb8e7900ae13fe7cb502aa1304413578edf8a2ce3e4bd2c96d6dd3a01db166"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_puntosdiapeaton/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6170
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_puntosdiapeaton/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18888
      sha256: "48301d9256312ce4b659ea5a12b4716ea69fa7b6c9e750c81b6a3961d9a8d653"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_puntosdiapeaton/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_puntosdiapeaton/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_puntosdiapeaton/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.151386, -16.541489, -68.077799, -16.485691]
---

# Puntos Dia del Peaton

Capa vectorial sit:puntosdiapeaton de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:puntosdiapeaton`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_puntosdiapeaton`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_puntosdiapeaton)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 24
- **Extensión WGS84:** `[-68.151386, -16.541489, -68.077799, -16.485691]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_puntosdiapeaton/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_puntosdiapeaton) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_puntosdiapeaton`).
[^metadata]: Metadatos de sit:puntosdiapeaton en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_puntosdiapeaton/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_puntosdiapeaton/datapackage.json`).
