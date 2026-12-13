---
type: "Dataset"
title: "Limites comunidades"
description: "Capa vectorial lapaz:comunidades_limites de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_comunidades_limites"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_comunidades_limites)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_comunidades_limites/metadata.json"
    title: "Metadatos de lapaz:comunidades_limites en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_comunidades_limites/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Limites comunidades"
    alt_label:
      - "lapaz:comunidades_limites"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_comunidades_limites"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_comunidades_limites/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 309309
      sha256: "a01b43e9e0589ef39023b3a5cb1dc21f757e6a7512c55d39ea5b8025b4aad72b"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_comunidades_limites/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 907898
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_comunidades_limites/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 150745
      sha256: "63bb71b9d5fd71543e58276287b67be58b5e3f9f8d6d056c8afe341cbc891448"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_comunidades_limites/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_comunidades_limites/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_comunidades_limites/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.56181, -67.623637, -15.496734]
---

# Limites comunidades

Capa vectorial lapaz:comunidades_limites de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:comunidades_limites`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_comunidades_limites`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_comunidades_limites)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 98
- **Extensión WGS84:** `[-68.261104, -16.56181, -67.623637, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_comunidades_limites/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_comunidades_limites) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_comunidades_limites`).
[^metadata]: Metadatos de lapaz:comunidades_limites en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_comunidades_limites/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_comunidades_limites/datapackage.json`).
