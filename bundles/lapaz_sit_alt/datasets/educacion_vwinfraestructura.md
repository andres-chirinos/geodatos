---
type: "Dataset"
title: "vwInfraestructura"
description: "Capa vectorial Educacion:vwInfraestructura de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_educacion_vwinfraestructura"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_educacion_vwinfraestructura)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/educacion_vwinfraestructura/metadata.json"
    title: "Metadatos de Educacion:vwInfraestructura en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/educacion_vwinfraestructura/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vwInfraestructura"
    alt_label:
      - "Educacion:vwInfraestructura"
      - "geodatosbolivia_lapaz_sit_alt_educacion_vwinfraestructura"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_educacion_vwinfraestructura/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 90602
      sha256: "76de60e204eaa7396995b05d2ab081da9272aaf6d1150ad154ac3ed4a8695d5e"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_educacion_vwinfraestructura/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2055106
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_educacion_vwinfraestructura/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43498
      sha256: "8981738bff03c87105238f0adff1783d25ae2ba7fdd0b45b9ae0848d8b1b7722"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/educacion_vwinfraestructura/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/educacion_vwinfraestructura/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/educacion_vwinfraestructura/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167835, -16.58993, -67.667347, -15.666624]
---

# vwInfraestructura

Capa vectorial Educacion:vwInfraestructura de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Educacion:vwInfraestructura`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_educacion_vwinfraestructura`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_educacion_vwinfraestructura)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 851
- **Extensión WGS84:** `[-68.167835, -16.58993, -67.667347, -15.666624]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/educacion_vwinfraestructura/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_educacion_vwinfraestructura) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_educacion_vwinfraestructura`).
[^metadata]: Metadatos de Educacion:vwInfraestructura en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/educacion_vwinfraestructura/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/educacion_vwinfraestructura/datapackage.json`).
