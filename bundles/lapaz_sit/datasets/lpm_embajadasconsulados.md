---
type: "Dataset"
title: "Embajadas y Consulados"
description: "Agencia La Paz Maravillosa, Embajadas y Consulados"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_embajadasconsulados"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_embajadasconsulados)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_embajadasconsulados/metadata.json"
    title: "Metadatos de lpm:embajadasconsulados en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_embajadasconsulados/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Embajadas y Consulados"
    alt_label:
      - "lpm:embajadasconsulados"
      - "geodatosbolivia_lapaz_sit_lpm_embajadasconsulados"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_embajadasconsulados/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9970
      sha256: "6d22e3af7fc3102609820c948abfb8fff919bddd6a9f766d87d59b298f7b1b1b"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_embajadasconsulados/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27974
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_lpm_embajadasconsulados/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19935
      sha256: "ed89110b2289906e78173dc6a06bc76e888ab9c3b03d2c38c16c3b74d6f8db61"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_embajadasconsulados/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_embajadasconsulados/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_embajadasconsulados/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.132121, -16.545902, -68.061372, -16.500969]
---

# Embajadas y Consulados

Agencia La Paz Maravillosa, Embajadas y Consulados

## Ficha técnica

- **Capa original:** `lpm:embajadasconsulados`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_lpm_embajadasconsulados`](https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_embajadasconsulados)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 55
- **Extensión WGS84:** `[-68.132121, -16.545902, -68.061372, -16.500969]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_embajadasconsulados/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_lpm_embajadasconsulados) (`https://archive.org/details/geodatosbolivia_lapaz_sit_lpm_embajadasconsulados`).
[^metadata]: Metadatos de lpm:embajadasconsulados en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_embajadasconsulados/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/lpm_embajadasconsulados/datapackage.json`).
