---
type: "Dataset"
title: "Mapa de Riesgos 2011"
description: "Capa vectorial lapaz:riesgos2011b de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_riesgos2011b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_riesgos2011b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgos2011b/metadata.json"
    title: "Metadatos de lapaz:riesgos2011b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgos2011b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Riesgos 2011"
    alt_label:
      - "lapaz:riesgos2011b"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_riesgos2011b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_riesgos2011b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 755221
      sha256: "08874172729eab3b13bf1757bce1e16c6ca3c7ffaaf618787853b2053f2a1b4d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_riesgos2011b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3436182
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_riesgos2011b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 710167
      sha256: "009040a35fff5d6a3d20231d7774e5de63d91006c21115be785bb0e66877763f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgos2011b/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgos2011b/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgos2011b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171015, -16.602041, -68.025271, -16.436584]
---

# Mapa de Riesgos 2011

Capa vectorial lapaz:riesgos2011b de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:riesgos2011b`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_riesgos2011b`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_riesgos2011b)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5321
- **Extensión WGS84:** `[-68.171015, -16.602041, -68.025271, -16.436584]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgos2011b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_riesgos2011b) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_riesgos2011b`).
[^metadata]: Metadatos de lapaz:riesgos2011b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgos2011b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_riesgos2011b/datapackage.json`).
