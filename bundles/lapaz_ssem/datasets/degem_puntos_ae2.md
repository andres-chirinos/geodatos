---
type: "Dataset"
title: "puntos_ae2"
description: "Capa vectorial DEGEM:puntos_ae2 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_puntos_ae2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_puntos_ae2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae2/metadata.json"
    title: "Metadatos de DEGEM:puntos_ae2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "puntos_ae2"
    alt_label:
      - "DEGEM:puntos_ae2"
      - "geodatosbolivia_lapaz_ssem_degem_puntos_ae2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_puntos_ae2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1933883
      sha256: "7526e9c7983809044b7fd75fa33c133d2e814a65a3741c9395920f881b411b59"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_puntos_ae2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11987519
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_puntos_ae2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 152189
      sha256: "5f4f3f4de572c6524eed777688408133fc923931a9a2a5a19d20c1c692ef1d35"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae2/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.250117, -89.999284, 92.719642, 16.574997]
---

# puntos_ae2

Capa vectorial DEGEM:puntos_ae2 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:puntos_ae2`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_puntos_ae2`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_puntos_ae2)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 39034
- **Extensión WGS84:** `[-68.250117, -89.999284, 92.719642, 16.574997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_puntos_ae2) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_puntos_ae2`).
[^metadata]: Metadatos de DEGEM:puntos_ae2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae2/datapackage.json`).
