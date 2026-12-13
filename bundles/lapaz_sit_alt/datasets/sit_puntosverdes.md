---
type: "Dataset"
title: "Medio ambiente puntos verdes"
description: "Capa vectorial sit:puntosverdes de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_puntosverdes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_puntosverdes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_puntosverdes/metadata.json"
    title: "Metadatos de sit:puntosverdes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_puntosverdes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Medio ambiente puntos verdes"
    alt_label:
      - "sit:puntosverdes"
      - "geodatosbolivia_lapaz_sit_alt_sit_puntosverdes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_puntosverdes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4291
      sha256: "e3a2210c0310b6bbe021729e3898a4eabedd8eb8eadf0b6fd9d0c2b545916807"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_puntosverdes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 797
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_puntosverdes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16685
      sha256: "8f0b390ece5ebf9eeb46d214ee532bab6e222b9e34f9163d49982bd48f804f0d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_puntosverdes/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_puntosverdes/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_puntosverdes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.126013, -16.504683, -68.126013, -16.504683]
---

# Medio ambiente puntos verdes

Capa vectorial sit:puntosverdes de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:puntosverdes`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_puntosverdes`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_puntosverdes)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.126013, -16.504683, -68.126013, -16.504683]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_puntosverdes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_puntosverdes) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_puntosverdes`).
[^metadata]: Metadatos de sit:puntosverdes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_puntosverdes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_puntosverdes/datapackage.json`).
