---
type: "Dataset"
title: "vias_3857"
description: "Capa vectorial DEGEM:vias_3857 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_vias_3857"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_vias_3857)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_3857/metadata.json"
    title: "Metadatos de DEGEM:vias_3857 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_3857/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vias_3857"
    alt_label:
      - "DEGEM:vias_3857"
      - "geodatosbolivia_lapaz_ssem_degem_vias_3857"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_vias_3857/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2152659
      sha256: "714870c372151b0bd5282013b6053038e767ca7b9183d259edab448d520ff9d0"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_vias_3857/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18155509
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_vias_3857/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 875483
      sha256: "27f42173d1937abeb0d7de058771a41708ffca57a5c2cda7ea2d8efe850088e5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_3857/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_3857/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_3857/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171094, -16.6152, -68.024209, -16.410655]
---

# vias_3857

Capa vectorial DEGEM:vias_3857 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:vias_3857`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_vias_3857`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_vias_3857)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:3857`
- **Número de entidades:** 23919
- **Extensión WGS84:** `[-68.171094, -16.6152, -68.024209, -16.410655]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_3857/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_vias_3857) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_vias_3857`).
[^metadata]: Metadatos de DEGEM:vias_3857 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_3857/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_vias_3857/datapackage.json`).
