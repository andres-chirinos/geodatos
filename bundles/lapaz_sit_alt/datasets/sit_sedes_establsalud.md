---
type: "Dataset"
title: "Establecimientos de Salud SEDES"
description: "Establecimientos de salud, según el Servicio Departamental de Salud La Paz"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_sedes_establsalud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_sedes_establsalud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sedes_establsalud/metadata.json"
    title: "Metadatos de sit:sedes_establsalud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sedes_establsalud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Establecimientos de Salud SEDES"
    alt_label:
      - "sit:sedes_establsalud"
      - "geodatosbolivia_lapaz_sit_alt_sit_sedes_establsalud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_sedes_establsalud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 40730
      sha256: "888c23fae22bda09fe6cd383a16c267025f5c88428d0164563afded6b9396aa2"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_sedes_establsalud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 194570
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_sedes_establsalud/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45325
      sha256: "555d43705ae9400807a8a6c68b0e371bca79f8e7874e4c6de04cb8c202c1c1fc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sedes_establsalud/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sedes_establsalud/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sedes_establsalud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555988, -17.943445, -66.854089, -12.311475]
---

# Establecimientos de Salud SEDES

Establecimientos de salud, según el Servicio Departamental de Salud La Paz

## Ficha técnica

- **Capa original:** `sit:sedes_establsalud`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_sedes_establsalud`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_sedes_establsalud)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 792
- **Extensión WGS84:** `[-69.555988, -17.943445, -66.854089, -12.311475]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sedes_establsalud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_sedes_establsalud) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_sedes_establsalud`).
[^metadata]: Metadatos de sit:sedes_establsalud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sedes_establsalud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_sedes_establsalud/datapackage.json`).
