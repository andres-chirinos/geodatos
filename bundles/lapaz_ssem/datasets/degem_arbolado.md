---
type: "Dataset"
title: "arbolado"
description: "arbolado"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_arbolado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_arbolado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_arbolado/metadata.json"
    title: "Metadatos de DEGEM:arbolado en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_arbolado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "arbolado"
    alt_label:
      - "DEGEM:arbolado"
      - "geodatosbolivia_lapaz_ssem_degem_arbolado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_arbolado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6630536
      sha256: "4e36d4b979d51d84833c471edde3c61269fd7acca72a42326131b8ce2fb6a6a7"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_arbolado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 258137874
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_arbolado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 71515
      sha256: "372899bf9983590a44a62304fa59eec131ed4495adee3d4a0a5da091c767ee82"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_arbolado/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_arbolado/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_arbolado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169856, -16.611688, 4.827273, 6.571302]
---

# arbolado

arbolado

## Ficha técnica

- **Capa original:** `DEGEM:arbolado`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_arbolado`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_arbolado)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 69433
- **Extensión WGS84:** `[-68.169856, -16.611688, 4.827273, 6.571302]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_arbolado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_arbolado) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_arbolado`).
[^metadata]: Metadatos de DEGEM:arbolado en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_arbolado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_arbolado/datapackage.json`).
