---
type: "Dataset"
title: "Restriccion vehicular 2023"
description: "Area de restriccion vehicular 2023"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_movilidad_restriccionvehicular"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_movilidad_restriccionvehicular)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_restriccionvehicular/metadata.json"
    title: "Metadatos de movilidad:restriccionvehicular en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_restriccionvehicular/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Restriccion vehicular 2023"
    alt_label:
      - "movilidad:restriccionvehicular"
      - "geodatosbolivia_lapaz_sit_alt_movilidad_restriccionvehicular"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_movilidad_restriccionvehicular/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6916
      sha256: "91a395f6a8e1dd83f697591293a658a7b4de0a6879cde0bc3feb6e34480150b7"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_movilidad_restriccionvehicular/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10279
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_movilidad_restriccionvehicular/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19191
      sha256: "54a6f08777471d5ec8ac45e2a839ef53fd2f600f1a85b10caac6c353f62fc52e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_restriccionvehicular/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_restriccionvehicular/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_restriccionvehicular/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.156823, -16.512418, -68.115382, -16.484807]
---

# Restriccion vehicular 2023

Area de restriccion vehicular 2023

## Ficha técnica

- **Capa original:** `movilidad:restriccionvehicular`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_movilidad_restriccionvehicular`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_movilidad_restriccionvehicular)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.156823, -16.512418, -68.115382, -16.484807]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_restriccionvehicular/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_movilidad_restriccionvehicular) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_movilidad_restriccionvehicular`).
[^metadata]: Metadatos de movilidad:restriccionvehicular en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_restriccionvehicular/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_restriccionvehicular/datapackage.json`).
