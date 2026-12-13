---
type: "Dataset"
title: "Paradas 2019"
description: "Paradas de transporte publico 2019"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_movilidad_paradas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_movilidad_paradas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_paradas/metadata.json"
    title: "Metadatos de movilidad:paradas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_paradas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Paradas 2019"
    alt_label:
      - "movilidad:paradas"
      - "geodatosbolivia_lapaz_sit_alt_movilidad_paradas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_movilidad_paradas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 45894
      sha256: "a5d0da6e99f9b7711c0434e8f1431c4c6b6521ed61d000bf638ae9ea396b233d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_movilidad_paradas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 383869
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_movilidad_paradas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48710
      sha256: "f9d9d7c9a59e1808c6716f9ecc7848c6ca8e40dd7fe9352e428cbfd56e11d26b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_paradas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_paradas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_paradas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170962, -16.606912, -68.024254, -16.429794]
---

# Paradas 2019

Paradas de transporte publico 2019

## Ficha técnica

- **Capa original:** `movilidad:paradas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_movilidad_paradas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_movilidad_paradas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 921
- **Extensión WGS84:** `[-68.170962, -16.606912, -68.024254, -16.429794]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_paradas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_movilidad_paradas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_movilidad_paradas`).
[^metadata]: Metadatos de movilidad:paradas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_paradas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/movilidad_paradas/datapackage.json`).
