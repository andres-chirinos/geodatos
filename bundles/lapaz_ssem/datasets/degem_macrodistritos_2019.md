---
type: "Dataset"
title: "macrodistritos_2019"
description: "Capa vectorial DEGEM:macrodistritos_2019 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_macrodistritos_2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_macrodistritos_2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_macrodistritos_2019/metadata.json"
    title: "Metadatos de DEGEM:macrodistritos_2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_macrodistritos_2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "macrodistritos_2019"
    alt_label:
      - "DEGEM:macrodistritos_2019"
      - "geodatosbolivia_lapaz_ssem_degem_macrodistritos_2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_macrodistritos_2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 118461
      sha256: "b46568d81acf535a372285e90c8b6ee9b2a99778889e5b66cd9c82b740d29c37"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_macrodistritos_2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 414195
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_ssem_degem_macrodistritos_2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45464
      sha256: "fbbe03b077fa19361b3dacdc2a0d3ab6ec8a8597322dff1b7ad9197adf278cbd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_macrodistritos_2019/collection.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_macrodistritos_2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_macrodistritos_2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.608977, -67.623439, -15.496734]
---

# macrodistritos_2019

Capa vectorial DEGEM:macrodistritos_2019 de Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `DEGEM:macrodistritos_2019`[^metadata]
- **Fuente:** [Servicio de Seguimiento Estratégico Municipal del Gobierno Autónomo Municipal de La Paz](../services/lapaz_ssem.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_ssem_degem_macrodistritos_2019`](https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_macrodistritos_2019)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-68.261104, -16.608977, -67.623439, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_macrodistritos_2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_ssem_degem_macrodistritos_2019) (`https://archive.org/details/geodatosbolivia_lapaz_ssem_degem_macrodistritos_2019`).
[^metadata]: Metadatos de DEGEM:macrodistritos_2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_macrodistritos_2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_ssem/degem_macrodistritos_2019/datapackage.json`).
