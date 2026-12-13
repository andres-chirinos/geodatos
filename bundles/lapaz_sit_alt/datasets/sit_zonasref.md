---
type: "Dataset"
title: "zonas_gu2016"
description: "Capa vectorial sit:zonasref de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_zonasref"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_zonasref)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasref/metadata.json"
    title: "Metadatos de sit:zonasref en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasref/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "zonas_gu2016"
    alt_label:
      - "sit:zonasref"
      - "geodatosbolivia_lapaz_sit_alt_sit_zonasref"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_zonasref/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 230347
      sha256: "c11aeabc3febbd788703fe267d7975f7c8912dae1acfd3421b9c661c7131b4f4"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_zonasref/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 646779
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_zonasref/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 136408
      sha256: "ef50704461e8cae3a9d415d17f4a25c4bb34b9d3d3be9fc5253ded7cb074687d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasref/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasref/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasref/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17166, -16.61701, -68.021067, -16.434466]
---

# zonas_gu2016

Capa vectorial sit:zonasref de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:zonasref`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_zonasref`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_zonasref)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 188
- **Extensión WGS84:** `[-68.17166, -16.61701, -68.021067, -16.434466]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasref/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_zonasref) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_zonasref`).
[^metadata]: Metadatos de sit:zonasref en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasref/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasref/datapackage.json`).
