---
type: "Dataset"
title: "zonas_de_valor_3857"
description: "Capa vectorial DEGEM:zonas_de_valor_3857 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_zonas_de_valor_3857"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_zonas_de_valor_3857)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_de_valor_3857/metadata.json"
    title: "Metadatos de DEGEM:zonas_de_valor_3857 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_de_valor_3857/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "zonas_de_valor_3857"
    alt_label:
      - "DEGEM:zonas_de_valor_3857"
      - "geodatosbolivia_lapaz_ssem_degem_zonas_de_valor_3857"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_zonas_de_valor_3857/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 188212
      sha256: "d0e29abb4f86cbc12e93cf67db6de8054626c0df1f377793dfd25cd0042cbd33"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_zonas_de_valor_3857/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 843767
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_zonas_de_valor_3857/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 61696
      sha256: "faf83bd0bb28ad33b0ee5b125cc4320fc4be63fc51a6e7d63d83e46af346e9de"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_de_valor_3857/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_de_valor_3857/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_de_valor_3857/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.608977, -67.623989, -15.496734]
---

# zonas_de_valor_3857

Capa vectorial DEGEM:zonas_de_valor_3857 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:zonas_de_valor_3857`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_zonas_de_valor_3857`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_zonas_de_valor_3857)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:3857`
- **Número de entidades:** 108
- **Extensión WGS84:** `[-68.261104, -16.608977, -67.623989, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_de_valor_3857/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_zonas_de_valor_3857) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_zonas_de_valor_3857`).
[^metadata]: Metadatos de DEGEM:zonas_de_valor_3857 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_de_valor_3857/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_de_valor_3857/datapackage.json`).
