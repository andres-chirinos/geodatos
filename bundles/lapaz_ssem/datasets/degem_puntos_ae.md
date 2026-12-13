---
type: "Dataset"
title: "puntos_ae"
description: "Capa vectorial DEGEM:puntos_ae de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_puntos_ae"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_puntos_ae)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae/metadata.json"
    title: "Metadatos de DEGEM:puntos_ae en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "puntos_ae"
    alt_label:
      - "DEGEM:puntos_ae"
      - "geodatosbolivia_lapaz_ssem_degem_puntos_ae"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_puntos_ae/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2280029
      sha256: "eb0356b975e86392bf211cddcb5c1e3aa86dab4552f49df26bb252820044c186"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_puntos_ae/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14698449
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_puntos_ae/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 442067
      sha256: "aec3f6d1a7cec181858b0248d31983a0dd8ce77a2604cb65a0cecf7ce4b85f2f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170901, -16.603616, -68.026636, -16.109483]
---

# puntos_ae

Capa vectorial DEGEM:puntos_ae de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:puntos_ae`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_puntos_ae`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_puntos_ae)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 41722
- **Extensión WGS84:** `[-68.170901, -16.603616, -68.026636, -16.109483]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_puntos_ae) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_puntos_ae`).
[^metadata]: Metadatos de DEGEM:puntos_ae en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_puntos_ae/datapackage.json`).
