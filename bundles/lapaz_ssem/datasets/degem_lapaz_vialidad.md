---
type: "Dataset"
title: "lapaz_vialidad"
description: "Capa vectorial DEGEM:lapaz_vialidad de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_lapaz_vialidad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_lapaz_vialidad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_lapaz_vialidad/metadata.json"
    title: "Metadatos de DEGEM:lapaz_vialidad en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_lapaz_vialidad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "lapaz_vialidad"
    alt_label:
      - "DEGEM:lapaz_vialidad"
      - "geodatosbolivia_lapaz_ssem_degem_lapaz_vialidad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_lapaz_vialidad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2308029
      sha256: "2057b5491e2b144eb2cfe56b0f557afcede7d0202171c2eb3147801195db633f"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_lapaz_vialidad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17980955
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_lapaz_vialidad/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 984863
      sha256: "1f66ee7421dfb96ae257dfc2dd9d0ee35afc03a4d419be0508e2ba0262426f89"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_lapaz_vialidad/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_lapaz_vialidad/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_lapaz_vialidad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171094, -16.6152, -68.008089, -16.402924]
---

# lapaz_vialidad

Capa vectorial DEGEM:lapaz_vialidad de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:lapaz_vialidad`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_lapaz_vialidad`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_lapaz_vialidad)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 26003
- **Extensión WGS84:** `[-68.171094, -16.6152, -68.008089, -16.402924]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_lapaz_vialidad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_lapaz_vialidad) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_lapaz_vialidad`).
[^metadata]: Metadatos de DEGEM:lapaz_vialidad en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_lapaz_vialidad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_lapaz_vialidad/datapackage.json`).
