---
type: "Dataset"
title: "Plazas y Parques SITv2"
description: "Capa vectorial sit:plazasparques_sit de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_plazasparques_sit"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_plazasparques_sit)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plazasparques_sit/metadata.json"
    title: "Metadatos de sit:plazasparques_sit en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plazasparques_sit/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plazas y Parques SITv2"
    alt_label:
      - "sit:plazasparques_sit"
      - "geodatosbolivia_lapaz_sit_alt_sit_plazasparques_sit"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_plazasparques_sit/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 25953
      sha256: "78af6b738ba66a72738e1c63ead0dbb4e621385fe7db5f30cd74a3aefbc3b39d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_plazasparques_sit/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 162025
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_plazasparques_sit/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32034
      sha256: "c50a5631ba7472f190daedd977a26de99ac1e7a49822597614ba24fc1b79eb4a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plazasparques_sit/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plazasparques_sit/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plazasparques_sit/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169498, -16.59017, -68.044264, -16.447264]
---

# Plazas y Parques SITv2

Capa vectorial sit:plazasparques_sit de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:plazasparques_sit`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_plazasparques_sit`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_plazasparques_sit)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 441
- **Extensión WGS84:** `[-68.169498, -16.59017, -68.044264, -16.447264]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plazasparques_sit/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_plazasparques_sit) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_plazasparques_sit`).
[^metadata]: Metadatos de sit:plazasparques_sit en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plazasparques_sit/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plazasparques_sit/datapackage.json`).
