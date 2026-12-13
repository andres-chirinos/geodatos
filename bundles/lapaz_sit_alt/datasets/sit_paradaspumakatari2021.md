---
type: "Dataset"
title: "Paradas Pumakatari 2021"
description: "Capa vectorial sit:paradaspumakatari2021 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_paradaspumakatari2021"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_paradaspumakatari2021)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_paradaspumakatari2021/metadata.json"
    title: "Metadatos de sit:paradaspumakatari2021 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_paradaspumakatari2021/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Paradas Pumakatari 2021"
    alt_label:
      - "sit:paradaspumakatari2021"
      - "geodatosbolivia_lapaz_sit_alt_sit_paradaspumakatari2021"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_paradaspumakatari2021/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27564
      sha256: "0dc55568e19203971359a9bd45a0bb71ff13361ce014adfab3bc5e0d76e9e256"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_paradaspumakatari2021/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 165527
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_paradaspumakatari2021/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32392
      sha256: "1d8cffab35d4efc3148fc79f7c2ef6ac52828a323325ed6c1d1076a992176d84"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_paradaspumakatari2021/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_paradaspumakatari2021/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_paradaspumakatari2021/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.168796, -16.600285, -68.037047, -16.443006]
---

# Paradas Pumakatari 2021

Capa vectorial sit:paradaspumakatari2021 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:paradaspumakatari2021`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_paradaspumakatari2021`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_paradaspumakatari2021)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 635
- **Extensión WGS84:** `[-68.168796, -16.600285, -68.037047, -16.443006]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_paradaspumakatari2021/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_paradaspumakatari2021) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_paradaspumakatari2021`).
[^metadata]: Metadatos de sit:paradaspumakatari2021 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_paradaspumakatari2021/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_paradaspumakatari2021/datapackage.json`).
