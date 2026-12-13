---
type: "Dataset"
title: "Catastro vias"
description: "Catastro vias fuera de linea"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_vias2_sc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_vias2_sc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vias2_sc/metadata.json"
    title: "Metadatos de catastro:vias2_SC en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vias2_sc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Catastro vias"
    alt_label:
      - "catastro:vias2_SC"
      - "geodatosbolivia_lapaz_sit_alt_catastro_vias2_sc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_vias2_sc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3147246
      sha256: "5b4c4c889cebb44adbc83af556a4a660838b3a6a90674afbebb9a8facbe165de"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_vias2_sc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14930064
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_vias2_sc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1092797
      sha256: "321e547aff146f5dbc2bbc1f2d69ce347ddd7b839237e8f7f5b3bbce27ae5313"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vias2_sc/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vias2_sc/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vias2_sc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.242745, -16.608227, -67.656172, -15.66769]
---

# Catastro vias

Catastro vias fuera de linea

## Ficha técnica

- **Capa original:** `catastro:vias2_SC`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_vias2_sc`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_vias2_sc)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 27904
- **Extensión WGS84:** `[-68.242745, -16.608227, -67.656172, -15.66769]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vias2_sc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_vias2_sc) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_vias2_sc`).
[^metadata]: Metadatos de catastro:vias2_SC en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vias2_sc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vias2_sc/datapackage.json`).
