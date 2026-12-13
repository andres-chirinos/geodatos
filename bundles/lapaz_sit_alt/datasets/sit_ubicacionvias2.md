---
type: "Dataset"
title: "Localización de vias"
description: "Capa vectorial sit:ubicacionvias2 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ubicacionvias2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ubicacionvias2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ubicacionvias2/metadata.json"
    title: "Metadatos de sit:ubicacionvias2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ubicacionvias2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de vias"
    alt_label:
      - "sit:ubicacionvias2"
      - "geodatosbolivia_lapaz_sit_alt_sit_ubicacionvias2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ubicacionvias2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 324091
      sha256: "69b9571badfbe0bb7e851489d2ccba66a17d7be84207ed508152e26f5068516b"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ubicacionvias2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1931751
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ubicacionvias2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 176320
      sha256: "e24618ed0f57f639cb182266646144e0130be8a9e515d114d24800c7a3574e76"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ubicacionvias2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ubicacionvias2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ubicacionvias2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170742, -16.604586, -68.026179, -16.436225]
---

# Localización de vias

Capa vectorial sit:ubicacionvias2 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:ubicacionvias2`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_ubicacionvias2`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ubicacionvias2)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5540
- **Extensión WGS84:** `[-68.170742, -16.604586, -68.026179, -16.436225]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ubicacionvias2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ubicacionvias2) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ubicacionvias2`).
[^metadata]: Metadatos de sit:ubicacionvias2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ubicacionvias2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ubicacionvias2/datapackage.json`).
