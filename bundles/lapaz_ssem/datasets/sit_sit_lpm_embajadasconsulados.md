---
type: "Dataset"
title: "sit_lpm_embajadasconsulados"
description: "Capa vectorial sit:sit_lpm_embajadasconsulados de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_ssem"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_lpm_embajadasconsulados"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_sit_sit_lpm_embajadasconsulados)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_embajadasconsulados/metadata.json"
    title: "Metadatos de sit:sit_lpm_embajadasconsulados en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_embajadasconsulados/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "sit_lpm_embajadasconsulados"
    alt_label:
      - "sit:sit_lpm_embajadasconsulados"
      - "geodatosbolivia_lapaz_ssem_sit_sit_lpm_embajadasconsulados"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_lpm_embajadasconsulados/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9774
      sha256: "7fe514afced86c1dfc720cffb0f9d2c66429a17a154b9c2f3519702a0a78208e"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_lpm_embajadasconsulados/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25421
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_sit_sit_lpm_embajadasconsulados/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19553
      sha256: "9e1426f8a497435b6f025578e9f76f9abeae0a0f054f775cd00efb907ccf86e0"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_ssem.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_embajadasconsulados/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_embajadasconsulados/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_embajadasconsulados/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.132121, -16.545902, -68.061372, -16.500969]
---

# sit_lpm_embajadasconsulados

Capa vectorial sit:sit_lpm_embajadasconsulados de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:sit_lpm_embajadasconsulados`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_sit_sit_lpm_embajadasconsulados`](https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_lpm_embajadasconsulados)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 50
- **Extensión WGS84:** `[-68.132121, -16.545902, -68.061372, -16.500969]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_embajadasconsulados/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_sit_sit_lpm_embajadasconsulados) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_sit_sit_lpm_embajadasconsulados`).
[^metadata]: Metadatos de sit:sit_lpm_embajadasconsulados en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_embajadasconsulados/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/sit_sit_lpm_embajadasconsulados/datapackage.json`).
