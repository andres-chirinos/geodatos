---
type: "Dataset"
title: "Rutas Dia del Peaton"
description: "Capa vectorial sit:rutaspeaton de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_rutaspeaton"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_rutaspeaton)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_rutaspeaton/metadata.json"
    title: "Metadatos de sit:rutaspeaton en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_rutaspeaton/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rutas Dia del Peaton"
    alt_label:
      - "sit:rutaspeaton"
      - "geodatosbolivia_lapaz_sit_sit_rutaspeaton"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_rutaspeaton/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5074
      sha256: "bd059586fcd8e8ed1afdf446b02b1b9699b11f9f938b1069be6947f032405f38"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_rutaspeaton/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7688
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_rutaspeaton/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20249
      sha256: "e902c4769591a77ff059facb8646b32a65f1b8260c3716740efd9cc2fc7b7c76"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_rutaspeaton/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_rutaspeaton/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_rutaspeaton/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.14169, -16.541624, -68.077806, -16.488579]
---

# Rutas Dia del Peaton

Capa vectorial sit:rutaspeaton de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:rutaspeaton`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_rutaspeaton`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_rutaspeaton)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-68.14169, -16.541624, -68.077806, -16.488579]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_rutaspeaton/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_rutaspeaton) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_rutaspeaton`).
[^metadata]: Metadatos de sit:rutaspeaton en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_rutaspeaton/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_rutaspeaton/datapackage.json`).
