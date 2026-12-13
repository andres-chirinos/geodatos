---
type: "Dataset"
title: "ae_bebidas"
description: "Capa vectorial DEGEM:ae_bebidas de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_ae_bebidas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_ae_bebidas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_bebidas/metadata.json"
    title: "Metadatos de DEGEM:ae_bebidas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_bebidas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ae_bebidas"
    alt_label:
      - "DEGEM:ae_bebidas"
      - "geodatosbolivia_lapaz_ssem_degem_ae_bebidas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_ae_bebidas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2278112
      sha256: "533b4ea4a53b86b4f1b0df7a6c41c00039f05487b5aaabdfb0b74728339a9c04"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_ae_bebidas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14764367
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_ae_bebidas/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_bebidas/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_bebidas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_bebidas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170901, -16.603616, -68.026636, -16.109483]
---

# ae_bebidas

Capa vectorial DEGEM:ae_bebidas de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:ae_bebidas`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_ae_bebidas`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_ae_bebidas)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 41722
- **Extensión WGS84:** `[-68.170901, -16.603616, -68.026636, -16.109483]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_bebidas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_ae_bebidas) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_ae_bebidas`).
[^metadata]: Metadatos de DEGEM:ae_bebidas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_bebidas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_ae_bebidas/datapackage.json`).
