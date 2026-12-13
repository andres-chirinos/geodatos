---
type: "Dataset"
title: "Hospital de Clinicas - valoracion"
description: "Hospital de Clínicas, Valoracion, DM 17/2025"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_hospclinicas_valoracion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_hospclinicas_valoracion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_hospclinicas_valoracion/metadata.json"
    title: "Metadatos de patrimonio:hospClinicas_valoracion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_hospclinicas_valoracion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Hospital de Clinicas - valoracion"
    alt_label:
      - "patrimonio:hospClinicas_valoracion"
      - "geodatosbolivia_lapaz_sit_alt_patrimonio_hospclinicas_valoracion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_hospclinicas_valoracion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7016
      sha256: "5d40fadfa1c76c0a0266dccb1de2b3c3c266f1e6464031648a079201c1355383"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_hospclinicas_valoracion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18467
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_hospclinicas_valoracion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18397
      sha256: "edaa3cb8abb2c26fe395feb80ac2c109dd6608609c8f7693e61982de5444297c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_hospclinicas_valoracion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_hospclinicas_valoracion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_hospclinicas_valoracion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.119869, -16.508525, -68.117513, -16.506286]
---

# Hospital de Clinicas - valoracion

Hospital de Clínicas, Valoracion, DM 17/2025

## Ficha técnica

- **Capa original:** `patrimonio:hospClinicas_valoracion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_patrimonio_hospclinicas_valoracion`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_hospclinicas_valoracion)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-68.119869, -16.508525, -68.117513, -16.506286]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_hospclinicas_valoracion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_hospclinicas_valoracion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_hospclinicas_valoracion`).
[^metadata]: Metadatos de patrimonio:hospClinicas_valoracion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_hospclinicas_valoracion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_hospclinicas_valoracion/datapackage.json`).
