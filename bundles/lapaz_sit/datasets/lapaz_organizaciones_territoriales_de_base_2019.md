---
type: "Dataset"
title: "otb_2019"
description: "Capa vectorial lapaz:Organizaciones Territoriales de Base 2019 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_organizaciones_territoriales_de_base_2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_organizaciones_territoriales_de_base_2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_organizaciones_territoriales_de_base_2019/metadata.json"
    title: "Metadatos de lapaz:Organizaciones Territoriales de Base 2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_organizaciones_territoriales_de_base_2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "otb_2019"
    alt_label:
      - "lapaz:Organizaciones Territoriales de Base 2019"
      - "geodatosbolivia_lapaz_sit_lapaz_organizaciones_territoriales_de_base_2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_organizaciones_territoriales_de_base_2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 644422
      sha256: "06579ebc432cc1b7e93dba8b883a4f5a495fa8901bf440e0f43cd87f7be18226"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_organizaciones_territoriales_de_base_2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2448905
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lapaz_organizaciones_territoriales_de_base_2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 257733
      sha256: "18d201f6acaca6d912d1a3debfb57bf9ca2a259aa660ab8743ead6583a46428f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_organizaciones_territoriales_de_base_2019/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_organizaciones_territoriales_de_base_2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_organizaciones_territoriales_de_base_2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17166, -16.616965, -68.01973, -16.42464]
---

# otb_2019

Capa vectorial lapaz:Organizaciones Territoriales de Base 2019 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:Organizaciones Territoriales de Base 2019`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lapaz_organizaciones_territoriales_de_base_2019`](https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_organizaciones_territoriales_de_base_2019)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 635
- **Extensión WGS84:** `[-68.17166, -16.616965, -68.01973, -16.42464]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_organizaciones_territoriales_de_base_2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lapaz_organizaciones_territoriales_de_base_2019) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lapaz_organizaciones_territoriales_de_base_2019`).
[^metadata]: Metadatos de lapaz:Organizaciones Territoriales de Base 2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_organizaciones_territoriales_de_base_2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lapaz_organizaciones_territoriales_de_base_2019/datapackage.json`).
