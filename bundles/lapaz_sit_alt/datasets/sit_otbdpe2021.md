---
type: "Dataset"
title: "OTBs DPE 2021"
description: "Capa vectorial sit:otbdpe2021 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_otbdpe2021"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_otbdpe2021)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbdpe2021/metadata.json"
    title: "Metadatos de sit:otbdpe2021 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbdpe2021/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OTBs DPE 2021"
    alt_label:
      - "sit:otbdpe2021"
      - "geodatosbolivia_lapaz_sit_alt_sit_otbdpe2021"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_otbdpe2021/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 998369
      sha256: "8f71b525bc6336d517388dab874939ae27c152fdac0c4426c8ee04c94790dc7d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_otbdpe2021/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3799569
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_otbdpe2021/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 196955
      sha256: "4d42a46844ac5c5a54664ff799682a0d40e1e473cf296bdeb4f0c1ed15ecd0a9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbdpe2021/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbdpe2021/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbdpe2021/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.250526, -16.609294, -67.623637, -15.496734]
---

# OTBs DPE 2021

Capa vectorial sit:otbdpe2021 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:otbdpe2021`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_otbdpe2021`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_otbdpe2021)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 727
- **Extensión WGS84:** `[-68.250526, -16.609294, -67.623637, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbdpe2021/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_otbdpe2021) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_otbdpe2021`).
[^metadata]: Metadatos de sit:otbdpe2021 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbdpe2021/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_otbdpe2021/datapackage.json`).
