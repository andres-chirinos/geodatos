---
type: "Dataset"
title: "Distritos numero de casos"
description: "Capa vectorial sit:distritos_nrocasos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_distritos_nrocasos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_distritos_nrocasos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_distritos_nrocasos/metadata.json"
    title: "Metadatos de sit:distritos_nrocasos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_distritos_nrocasos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distritos numero de casos"
    alt_label:
      - "sit:distritos_nrocasos"
      - "geodatosbolivia_lapaz_sit_sit_distritos_nrocasos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_distritos_nrocasos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 151174
      sha256: "164aa8731523c9c3db36e4c926c7afeb3f53344d6e1f697c2940ecbc697f3dea"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_distritos_nrocasos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 452109
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_distritos_nrocasos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 53210
      sha256: "26f61acdffb3507cb19bb156f1fc44f8c1ee42ede2cb065c1bcd643019af7e27"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_distritos_nrocasos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_distritos_nrocasos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_distritos_nrocasos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.608977, -67.623439, -15.496734]
---

# Distritos numero de casos

Capa vectorial sit:distritos_nrocasos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:distritos_nrocasos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_distritos_nrocasos`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_distritos_nrocasos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 23
- **Extensión WGS84:** `[-68.261104, -16.608977, -67.623439, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_distritos_nrocasos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_distritos_nrocasos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_distritos_nrocasos`).
[^metadata]: Metadatos de sit:distritos_nrocasos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_distritos_nrocasos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_distritos_nrocasos/datapackage.json`).
