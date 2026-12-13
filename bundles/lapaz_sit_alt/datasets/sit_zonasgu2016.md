---
type: "Dataset"
title: "Zonas Guia Urbana"
description: "Zonas Guia Urbana 2016, elaborado a partir de registros catastrales, planimetrias y OTBs."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_zonasgu2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_zonasgu2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasgu2016/metadata.json"
    title: "Metadatos de sit:zonasgu2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasgu2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas Guia Urbana"
    alt_label:
      - "sit:zonasgu2016"
      - "geodatosbolivia_lapaz_sit_alt_sit_zonasgu2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_zonasgu2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 230365
      sha256: "5e20f1ac57f35ce8283dfc318e1eb3a807ab23c2b7e434f5d39527b2346bae38"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_zonasgu2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 647343
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_zonasgu2016/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasgu2016/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasgu2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasgu2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17166, -16.61701, -68.021067, -16.434466]
---

# Zonas Guia Urbana

Zonas Guia Urbana 2016, elaborado a partir de registros catastrales, planimetrias y OTBs.

## Ficha técnica

- **Capa original:** `sit:zonasgu2016`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_zonasgu2016`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_zonasgu2016)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 188
- **Extensión WGS84:** `[-68.17166, -16.61701, -68.021067, -16.434466]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasgu2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_zonasgu2016) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_zonasgu2016`).
[^metadata]: Metadatos de sit:zonasgu2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasgu2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_zonasgu2016/datapackage.json`).
