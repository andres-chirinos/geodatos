---
type: "Dataset"
title: "Actividades Economicas EBA"
description: "Capa vectorial sit:actividadesEconomicasEBA de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_actividadeseconomicaseba"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_actividadeseconomicaseba)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_actividadeseconomicaseba/metadata.json"
    title: "Metadatos de sit:actividadesEconomicasEBA en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_actividadeseconomicaseba/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Actividades Economicas EBA"
    alt_label:
      - "sit:actividadesEconomicasEBA"
      - "geodatosbolivia_lapaz_sit_alt_sit_actividadeseconomicaseba"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_actividadeseconomicaseba/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12772
      sha256: "e3d038160626fb77f30c4205ef341e3604e5cc22d38fb8b77c0c986d06b3616c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_actividadeseconomicaseba/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 56025
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_actividadeseconomicaseba/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23722
      sha256: "caf8845cde0ad807efb196cc076944dd0b3bc69bffa1cc40e8cd075b4aae236f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_actividadeseconomicaseba/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_actividadeseconomicaseba/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_actividadeseconomicaseba/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.160304, -16.548385, -68.036069, -16.468721]
---

# Actividades Economicas EBA

Capa vectorial sit:actividadesEconomicasEBA de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:actividadesEconomicasEBA`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_actividadeseconomicaseba`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_actividadeseconomicaseba)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 105
- **Extensión WGS84:** `[-68.160304, -16.548385, -68.036069, -16.468721]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_actividadeseconomicaseba/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_actividadeseconomicaseba) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_actividadeseconomicaseba`).
[^metadata]: Metadatos de sit:actividadesEconomicasEBA en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_actividadeseconomicaseba/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_actividadeseconomicaseba/datapackage.json`).
