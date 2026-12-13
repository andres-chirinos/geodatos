---
type: "Dataset"
title: "riesgo_sistema_vial"
description: "Capa vectorial sit:riesgo_sistema_vial de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_sistema_vial"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_riesgo_sistema_vial)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_sistema_vial/metadata.json"
    title: "Metadatos de sit:riesgo_sistema_vial en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_sistema_vial/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "riesgo_sistema_vial"
    alt_label:
      - "sit:riesgo_sistema_vial"
      - "geodatosbolivia_lapaz_sit_alt_sit_riesgo_sistema_vial"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riesgo_sistema_vial/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 966099
      sha256: "d6c4647d4117c730d470437315a50941ca1b26eb9d7878f6a213e1173911c3a0"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riesgo_sistema_vial/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2786442
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_riesgo_sistema_vial/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 230147
      sha256: "b59f5b0f3e3a10e8c18511ec5a256f0728961313a8185e64b0ee9868270936c7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_sistema_vial/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_sistema_vial/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_sistema_vial/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.181988, -16.60905, -67.875337, -16.266273]
---

# riesgo_sistema_vial

Capa vectorial sit:riesgo_sistema_vial de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:riesgo_sistema_vial`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_riesgo_sistema_vial`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_sistema_vial)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2137
- **Extensión WGS84:** `[-68.181988, -16.60905, -67.875337, -16.266273]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_sistema_vial/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_riesgo_sistema_vial) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_riesgo_sistema_vial`).
[^metadata]: Metadatos de sit:riesgo_sistema_vial en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_sistema_vial/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_riesgo_sistema_vial/datapackage.json`).
