---
type: "Dataset"
title: "Paradas Pumakatari"
description: "Capa vectorial sit:paradaspumakatari de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_paradaspumakatari"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_paradaspumakatari)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_paradaspumakatari/metadata.json"
    title: "Metadatos de sit:paradaspumakatari en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_paradaspumakatari/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Paradas Pumakatari"
    alt_label:
      - "sit:paradaspumakatari"
      - "geodatosbolivia_lapaz_sit_alt_sit_paradaspumakatari"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_paradaspumakatari/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19105
      sha256: "06aa969d8181e57a7b10216113050e275bfca4da1ee07f46682e9bea4e8e71e0"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_paradaspumakatari/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 90040
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_paradaspumakatari/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26499
      sha256: "55f83f4662cbb7d02e8df6cfc5076051b527d9962d275d40eae0732b7fd3cfb1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_paradaspumakatari/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_paradaspumakatari/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_paradaspumakatari/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.153956, -16.545853, -68.037085, -16.443006]
---

# Paradas Pumakatari

Capa vectorial sit:paradaspumakatari de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:paradaspumakatari`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_paradaspumakatari`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_paradaspumakatari)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 423
- **Extensión WGS84:** `[-68.153956, -16.545853, -68.037085, -16.443006]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_paradaspumakatari/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_paradaspumakatari) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_paradaspumakatari`).
[^metadata]: Metadatos de sit:paradaspumakatari en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_paradaspumakatari/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_paradaspumakatari/datapackage.json`).
