---
type: "Dataset"
title: "Estilo cartilla en predios patrimoniales"
description: "Publicidad urbana en áreas patrimoniales"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_estilocartilla"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_patrimonio_estilocartilla)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_estilocartilla/metadata.json"
    title: "Metadatos de sit:patrimonio_estilocartilla en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_estilocartilla/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estilo cartilla en predios patrimoniales"
    alt_label:
      - "sit:patrimonio_estilocartilla"
      - "geodatosbolivia_lapaz_sit_alt_sit_patrimonio_estilocartilla"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_estilocartilla/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 199299
      sha256: "4aacf8a21b92a722fff1f0ea46d5c8fb80283172d3facdffb6ef30f73b5f8c83"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_estilocartilla/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 903897
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_estilocartilla/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 92112
      sha256: "d4fb6162c6acc1f572b4b545cf854e0e4da0df51b5803427a9e64d2ebd58cbec"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_estilocartilla/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_estilocartilla/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_estilocartilla/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.145701, -16.529352, -68.101193, -16.484051]
---

# Estilo cartilla en predios patrimoniales

Publicidad urbana en áreas patrimoniales

## Ficha técnica

- **Capa original:** `sit:patrimonio_estilocartilla`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_patrimonio_estilocartilla`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_estilocartilla)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1437
- **Extensión WGS84:** `[-68.145701, -16.529352, -68.101193, -16.484051]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_estilocartilla/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_patrimonio_estilocartilla) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_patrimonio_estilocartilla`).
[^metadata]: Metadatos de sit:patrimonio_estilocartilla en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_estilocartilla/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_patrimonio_estilocartilla/datapackage.json`).
