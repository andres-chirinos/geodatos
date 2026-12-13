---
type: "Dataset"
title: "Levantamientos lineales"
description: "Levantamientos lineales como ejes de via, cordones de acera, etc."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_levlinea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_levlinea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levlinea/metadata.json"
    title: "Metadatos de lev:levlinea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levlinea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Levantamientos lineales"
    alt_label:
      - "lev:levlinea"
      - "geodatosbolivia_lapaz_sit_alt_lev_levlinea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_levlinea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3248981
      sha256: "632a3c0187a68c2b83f5880195d708babf48626d0b5f4bcc87db1d9ec6f84a8e"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_levlinea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33760154
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_levlinea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 327571
      sha256: "f2b0ab3727f648afcabf1a0fc590cdabbfbbc98e4aff8df1fbe35316ed9aec67"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levlinea/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levlinea/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levlinea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165949, -16.590887, -68.022717, -16.435856]
---

# Levantamientos lineales

Levantamientos lineales como ejes de via, cordones de acera, etc.

## Ficha técnica

- **Capa original:** `lev:levlinea`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lev_levlinea`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_levlinea)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100000
- **Extensión WGS84:** `[-68.165949, -16.590887, -68.022717, -16.435856]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levlinea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_levlinea) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_levlinea`).
[^metadata]: Metadatos de lev:levlinea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levlinea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levlinea/datapackage.json`).
