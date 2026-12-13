---
type: "Dataset"
title: "smipfresado"
description: "Capa vectorial peaton:smipfresado de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_smipfresado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_peaton_smipfresado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smipfresado/metadata.json"
    title: "Metadatos de peaton:smipfresado en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smipfresado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "smipfresado"
    alt_label:
      - "peaton:smipfresado"
      - "geodatosbolivia_lapaz_ssem_peaton_smipfresado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_smipfresado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4132
      sha256: "f2971e9c2d2e2ef9a4db3f4856d7f44b3c1a923af41c2ad021e456999fda25d1"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_smipfresado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6138
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_peaton_smipfresado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17712
      sha256: "f725da5eb276901f4a92d9d3f2e665b9815697f1d659ebc930cf3b25f7c3e5bc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smipfresado/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smipfresado/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smipfresado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.119074, -16.502269, -68.105118, -16.493565]
---

# smipfresado

Capa vectorial peaton:smipfresado de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `peaton:smipfresado`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_peaton_smipfresado`](https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_smipfresado)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-68.119074, -16.502269, -68.105118, -16.493565]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smipfresado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_peaton_smipfresado) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_peaton_smipfresado`).
[^metadata]: Metadatos de peaton:smipfresado en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smipfresado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/peaton_smipfresado/datapackage.json`).
