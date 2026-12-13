---
type: "Dataset"
title: "Aire de rio trazo de obra hidraulica"
description: "Capa vectorial sit:ar_trazoobrahidraulica de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_trazoobrahidraulica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ar_trazoobrahidraulica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_trazoobrahidraulica/metadata.json"
    title: "Metadatos de sit:ar_trazoobrahidraulica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_trazoobrahidraulica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Aire de rio trazo de obra hidraulica"
    alt_label:
      - "sit:ar_trazoobrahidraulica"
      - "geodatosbolivia_lapaz_sit_alt_sit_ar_trazoobrahidraulica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_trazoobrahidraulica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1013089
      sha256: "5f03d9065250243d816c1d228e076ce6a3d0b17336f42176f4a3b112811830d8"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_trazoobrahidraulica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4450807
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ar_trazoobrahidraulica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 215479
      sha256: "6b4ca6d3c8d938ee75a36f19b7fc9d7a3c2c4d8530d13f14862cfc6633de67de"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_trazoobrahidraulica/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_trazoobrahidraulica/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_trazoobrahidraulica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170351, -16.56198, -68.033952, -16.44429]
---

# Aire de rio trazo de obra hidraulica

Capa vectorial sit:ar_trazoobrahidraulica de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:ar_trazoobrahidraulica`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_ar_trazoobrahidraulica`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_trazoobrahidraulica)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3546
- **Extensión WGS84:** `[-68.170351, -16.56198, -68.033952, -16.44429]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_trazoobrahidraulica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ar_trazoobrahidraulica) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ar_trazoobrahidraulica`).
[^metadata]: Metadatos de sit:ar_trazoobrahidraulica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_trazoobrahidraulica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ar_trazoobrahidraulica/datapackage.json`).
