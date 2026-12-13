---
type: "Dataset"
title: "Puestos de venta en vias públicas"
description: "Base SIGAE de puestos de venta en via publica."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sigae_puestosventa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sigae_puestosventa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sigae_puestosventa/metadata.json"
    title: "Metadatos de sigae:puestosventa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sigae_puestosventa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puestos de venta en vias públicas"
    alt_label:
      - "sigae:puestosventa"
      - "geodatosbolivia_lapaz_sit_alt_sigae_puestosventa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sigae_puestosventa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1525214
      sha256: "d9ec0825d65133f0715a08731b147ff16f1760b47cae18e25e99510611d12478"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sigae_puestosventa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7989811
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sigae_puestosventa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 434161
      sha256: "ee4717090932a990517a4762875df5737c6d75bbade6cef0c8cb60c721a0e6c6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sigae_puestosventa/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sigae_puestosventa/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sigae_puestosventa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171127, -16.57841, -68.039742, -16.447116]
---

# Puestos de venta en vias públicas

Base SIGAE de puestos de venta en via publica.

## Ficha técnica

- **Capa original:** `sigae:puestosventa`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sigae_puestosventa`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sigae_puestosventa)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 31879
- **Extensión WGS84:** `[-68.171127, -16.57841, -68.039742, -16.447116]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sigae_puestosventa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sigae_puestosventa) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sigae_puestosventa`).
[^metadata]: Metadatos de sigae:puestosventa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sigae_puestosventa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sigae_puestosventa/datapackage.json`).
