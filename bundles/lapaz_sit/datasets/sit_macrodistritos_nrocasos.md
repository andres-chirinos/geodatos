---
type: "Dataset"
title: "macrodistrito_nro_casos"
description: "Capa vectorial sit:macrodistritos_nrocasos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_macrodistritos_nrocasos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_macrodistritos_nrocasos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_macrodistritos_nrocasos/metadata.json"
    title: "Metadatos de sit:macrodistritos_nrocasos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_macrodistritos_nrocasos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "macrodistrito_nro_casos"
    alt_label:
      - "sit:macrodistritos_nrocasos"
      - "geodatosbolivia_lapaz_sit_sit_macrodistritos_nrocasos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_macrodistritos_nrocasos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 88576
      sha256: "aee97bbd955845f658895d3836d43b0cf39313919f794bd467e00102c66b89e4"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_macrodistritos_nrocasos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 270491
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_macrodistritos_nrocasos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43436
      sha256: "16e75649021275fadc583abad6269274db8a59062c66478f9e9fe9bf89cdb518"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_macrodistritos_nrocasos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_macrodistritos_nrocasos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_macrodistritos_nrocasos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.261104, -16.608977, -67.623439, -15.496734]
---

# macrodistrito_nro_casos

Capa vectorial sit:macrodistritos_nrocasos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:macrodistritos_nrocasos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_macrodistritos_nrocasos`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_macrodistritos_nrocasos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.261104, -16.608977, -67.623439, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_macrodistritos_nrocasos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_macrodistritos_nrocasos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_macrodistritos_nrocasos`).
[^metadata]: Metadatos de sit:macrodistritos_nrocasos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_macrodistritos_nrocasos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_macrodistritos_nrocasos/datapackage.json`).
