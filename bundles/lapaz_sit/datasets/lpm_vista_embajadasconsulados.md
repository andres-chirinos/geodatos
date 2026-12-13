---
type: "Dataset"
title: "Embajadas y Consulados"
description: "Agencia la paz maravilla"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_vista_embajadasconsulados"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_vista_embajadasconsulados)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_vista_embajadasconsulados/metadata.json"
    title: "Metadatos de lpm:vista_embajadasconsulados en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_vista_embajadasconsulados/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Embajadas y Consulados"
    alt_label:
      - "lpm:vista_embajadasconsulados"
      - "geodatosbolivia_lapaz_sit_lpm_vista_embajadasconsulados"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_vista_embajadasconsulados/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7581
      sha256: "b39045cc339b8bb0796a45bf9d0427efc6828f42e30a41524dbcdcdb930958ea"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_vista_embajadasconsulados/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19251
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_vista_embajadasconsulados/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18977
      sha256: "567a5c61676c3e4774e25ce31754ee680610dfc242cc80e7f2f496254c2e4f2d"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_vista_embajadasconsulados/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_vista_embajadasconsulados/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_vista_embajadasconsulados/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.132121, -16.545902, -68.061372, -16.500969]
---

# Embajadas y Consulados

Agencia la paz maravilla

## Ficha técnica

- **Capa original:** `lpm:vista_embajadasconsulados`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lpm_vista_embajadasconsulados`](https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_vista_embajadasconsulados)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 55
- **Extensión WGS84:** `[-68.132121, -16.545902, -68.061372, -16.500969]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_vista_embajadasconsulados/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_vista_embajadasconsulados) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_vista_embajadasconsulados`).
[^metadata]: Metadatos de lpm:vista_embajadasconsulados en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_vista_embajadasconsulados/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_vista_embajadasconsulados/datapackage.json`).
