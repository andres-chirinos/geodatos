---
type: "Dataset"
title: "Compilacion Manzanos 2011"
description: "Capa vectorial catastro:manzanas2 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_manzanas2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_manzanas2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas2/metadata.json"
    title: "Metadatos de catastro:manzanas2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Compilacion Manzanos 2011"
    alt_label:
      - "catastro:manzanas2"
      - "geodatosbolivia_lapaz_sit_alt_catastro_manzanas2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_manzanas2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5087803
      sha256: "597b6fb44ecbc761a6874f26cf1e41393295c4df42b388020e843380461413a5"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_manzanas2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12946879
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_manzanas2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1165933
      sha256: "3b09c2a51a50b6b156371eb25af3968f562b08bd8ac14d33a5249689fd83e959"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170935, -16.603663, -67.726345, -15.861864]
---

# Compilacion Manzanos 2011

Capa vectorial catastro:manzanas2 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:manzanas2`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_manzanas2`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_manzanas2)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 10049
- **Extensión WGS84:** `[-68.170935, -16.603663, -67.726345, -15.861864]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_manzanas2) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_manzanas2`).
[^metadata]: Metadatos de catastro:manzanas2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_manzanas2/datapackage.json`).
