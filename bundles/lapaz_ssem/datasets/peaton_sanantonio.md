---
type: "Dataset"
title: "sanantonio"
description: "Capa vectorial peaton:sanantonio de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_sanantonio"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_peaton_sanantonio)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_sanantonio/metadata.json"
    title: "Metadatos de peaton:sanantonio en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_sanantonio/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "sanantonio"
    alt_label:
      - "peaton:sanantonio"
      - "geodatosbolivia_lapaz_ssem_peaton_sanantonio"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_sanantonio/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7606
      sha256: "c57301a9ee7913326fc7298f2d40bda7f1185ab0067becb28cfed51435e5e9eb"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_sanantonio/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15674
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_sanantonio/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18417
      sha256: "a89f0fe9344aab674d5960361ed55e5756610a3575fd0b35e3c308c050e1717e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_sanantonio/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_sanantonio/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_sanantonio/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.11924, -16.502263, -68.105614, -16.49358]
---

# sanantonio

Capa vectorial peaton:sanantonio de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `peaton:sanantonio`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_peaton_sanantonio`](https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_sanantonio)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 35
- **Extensión WGS84:** `[-68.11924, -16.502263, -68.105614, -16.49358]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_sanantonio/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_peaton_sanantonio) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_sanantonio`).
[^metadata]: Metadatos de peaton:sanantonio en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_sanantonio/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_sanantonio/datapackage.json`).
