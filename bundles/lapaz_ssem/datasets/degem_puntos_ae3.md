---
type: "Dataset"
title: "puntos_ae3"
description: "Capa vectorial DEGEM:puntos_ae3 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_puntos_ae3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_puntos_ae3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae3/metadata.json"
    title: "Metadatos de DEGEM:puntos_ae3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "puntos_ae3"
    alt_label:
      - "DEGEM:puntos_ae3"
      - "geodatosbolivia_lapaz_ssem_degem_puntos_ae3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_puntos_ae3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2528544
      sha256: "d08e1624306502f412c7a5de0c8d868aa1fb87dc2a3bdf1f483c6eb9404a792c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_puntos_ae3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22233694
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_puntos_ae3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 162720
      sha256: "33b42d3fd64be152c64721f7ef2f16472f7938e4c9b039df58f809c3e4f21dfc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae3/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae3/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.510742, -17.23394, -66.884766, -13.892478]
---

# puntos_ae3

Capa vectorial DEGEM:puntos_ae3 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:puntos_ae3`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_puntos_ae3`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_puntos_ae3)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 44225
- **Extensión WGS84:** `[-68.510742, -17.23394, -66.884766, -13.892478]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_puntos_ae3) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_puntos_ae3`).
[^metadata]: Metadatos de DEGEM:puntos_ae3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae3/datapackage.json`).
