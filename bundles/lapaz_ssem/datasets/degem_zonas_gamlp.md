---
type: "Dataset"
title: "zonas_gamlp"
description: "Capa vectorial DEGEM:zonas_gamlp de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_zonas_gamlp"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_zonas_gamlp)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_gamlp/metadata.json"
    title: "Metadatos de DEGEM:zonas_gamlp en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_gamlp/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "zonas_gamlp"
    alt_label:
      - "DEGEM:zonas_gamlp"
      - "geodatosbolivia_lapaz_ssem_degem_zonas_gamlp"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_zonas_gamlp/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 230062
      sha256: "9fd230dd1db981b67ceb623a70546cb6fd3a73991080cc41620c2847c56899a4"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_zonas_gamlp/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 644252
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_zonas_gamlp/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 136006
      sha256: "d5963136e349b9df3cef815df60927be18d92dbd7a93d40481f02406c1c4b00e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_gamlp/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_gamlp/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_gamlp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17166, -16.61701, -68.021067, -16.434466]
---

# zonas_gamlp

Capa vectorial DEGEM:zonas_gamlp de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:zonas_gamlp`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_zonas_gamlp`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_zonas_gamlp)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 187
- **Extensión WGS84:** `[-68.17166, -16.61701, -68.021067, -16.434466]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_gamlp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_zonas_gamlp) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_zonas_gamlp`).
[^metadata]: Metadatos de DEGEM:zonas_gamlp en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_gamlp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_zonas_gamlp/datapackage.json`).
