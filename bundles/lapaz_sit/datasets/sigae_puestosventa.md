---
type: "Dataset"
title: "Puestos de venta en vias públicas"
description: "Base SIGAE de puestos de venta en via publica."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sigae_puestosventa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sigae_puestosventa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sigae_puestosventa/metadata.json"
    title: "Metadatos de sigae:puestosventa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sigae_puestosventa/datapackage.json"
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
      - "geodatosbolivia_lapaz_sit_sigae_puestosventa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sigae_puestosventa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 221544
      sha256: "41bd5fb24917531a42046307324a2941ea9bf99e47afad6f2dc4526fd8fb69e5"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sigae_puestosventa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1247377
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sigae_puestosventa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 86302
      sha256: "a9884e1a639d117e54271c8f13ad004ba4f2b2405322bbb1e4d7387dbee132d5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sigae_puestosventa/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sigae_puestosventa/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sigae_puestosventa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167935, -16.516175, -68.100038, -16.456047]
---

# Puestos de venta en vias públicas

Base SIGAE de puestos de venta en via publica.

## Ficha técnica

- **Capa original:** `sigae:puestosventa`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sigae_puestosventa`](https://archive.org/details/geodatosbolivia_lapaz_sit_sigae_puestosventa)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5000
- **Extensión WGS84:** `[-68.167935, -16.516175, -68.100038, -16.456047]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sigae_puestosventa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sigae_puestosventa) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sigae_puestosventa`).
[^metadata]: Metadatos de sigae:puestosventa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sigae_puestosventa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sigae_puestosventa/datapackage.json`).
