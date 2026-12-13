---
type: "Dataset"
title: "Trazos Hospital de Clinicas"
description: "Trazos hospital de Clínicas, DM 17 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_hospclinicas_linea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_hospclinicas_linea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_hospclinicas_linea/metadata.json"
    title: "Metadatos de patrimonio:hospClinicas_linea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_hospclinicas_linea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Trazos Hospital de Clinicas"
    alt_label:
      - "patrimonio:hospClinicas_linea"
      - "geodatosbolivia_lapaz_sit_alt_patrimonio_hospclinicas_linea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_hospclinicas_linea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 59348
      sha256: "dbfbcf4f9af8291a5e97a337f7a9952c0609af3994a1b626300a852c8d7f1e98"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_hospclinicas_linea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 644764
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_patrimonio_hospclinicas_linea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39600
      sha256: "6f92fb395de385b381bfb7c6ff11a5ffcbb265d074bc0d1f1a824f35d7793569"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_hospclinicas_linea/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_hospclinicas_linea/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_hospclinicas_linea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.120013, -16.508656, -68.117159, -16.505826]
---

# Trazos Hospital de Clinicas

Trazos hospital de Clínicas, DM 17 2025

## Ficha técnica

- **Capa original:** `patrimonio:hospClinicas_linea`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_patrimonio_hospclinicas_linea`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_hospclinicas_linea)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2101
- **Extensión WGS84:** `[-68.120013, -16.508656, -68.117159, -16.505826]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_hospclinicas_linea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_patrimonio_hospclinicas_linea) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_patrimonio_hospclinicas_linea`).
[^metadata]: Metadatos de patrimonio:hospClinicas_linea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_hospclinicas_linea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/patrimonio_hospclinicas_linea/datapackage.json`).
