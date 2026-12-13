---
type: "Dataset"
title: "analisis lotes catastro"
description: "Capa vectorial catastro:acat_lotes de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_acat_lotes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_acat_lotes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_acat_lotes/metadata.json"
    title: "Metadatos de catastro:acat_lotes en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_acat_lotes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "analisis lotes catastro"
    alt_label:
      - "catastro:acat_lotes"
      - "geodatosbolivia_lapaz_sit_alt_catastro_acat_lotes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_acat_lotes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18841669
      sha256: "9524de3c2098ecb137bb9d8eb9d524df439d9f488b67e1f24a12e904f220c6bb"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_acat_lotes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 99609115
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_acat_lotes/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4602457
      sha256: "acff221acd08154b42b80c7940c19c1245ba851e8df08fb0b62495d3d4b6fb8c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_acat_lotes/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_acat_lotes/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_acat_lotes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170926, -16.608152, -67.656207, -15.667501]
---

# analisis lotes catastro

Capa vectorial catastro:acat_lotes de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:acat_lotes`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_acat_lotes`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_acat_lotes)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100000
- **Extensión WGS84:** `[-68.170926, -16.608152, -67.656207, -15.667501]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_acat_lotes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_acat_lotes) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_acat_lotes`).
[^metadata]: Metadatos de catastro:acat_lotes en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_acat_lotes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_acat_lotes/datapackage.json`).
