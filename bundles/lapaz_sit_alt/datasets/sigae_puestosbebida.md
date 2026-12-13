---
type: "Dataset"
title: "Puestos de venta de bebidas alcoholicas"
description: "Puestos de venta en vía publica donde también se permite venta de bebidas alcohólicas, base SIGAE O.D. 165/14."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sigae_puestosbebida"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sigae_puestosbebida)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sigae_puestosbebida/metadata.json"
    title: "Metadatos de sigae:puestosbebida en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sigae_puestosbebida/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puestos de venta de bebidas alcoholicas"
    alt_label:
      - "sigae:puestosbebida"
      - "geodatosbolivia_lapaz_sit_alt_sigae_puestosbebida"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sigae_puestosbebida/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5262
      sha256: "89646d5d8419333865aafabcf9860c40a3b68a466f2d2d42b7324f03fb54d9a1"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sigae_puestosbebida/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18806
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sigae_puestosbebida/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19267
      sha256: "d1fd555990eb0943d075d047c1212e0d1e7dc0c60f4a810611710690d7460fea"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sigae_puestosbebida/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sigae_puestosbebida/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sigae_puestosbebida/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.144774, -16.503536, -68.134105, -16.492993]
---

# Puestos de venta de bebidas alcoholicas

Puestos de venta en vía publica donde también se permite venta de bebidas alcohólicas, base SIGAE O.D. 165/14.

## Ficha técnica

- **Capa original:** `sigae:puestosbebida`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sigae_puestosbebida`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sigae_puestosbebida)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 96
- **Extensión WGS84:** `[-68.144774, -16.503536, -68.134105, -16.492993]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sigae_puestosbebida/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sigae_puestosbebida) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sigae_puestosbebida`).
[^metadata]: Metadatos de sigae:puestosbebida en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sigae_puestosbebida/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sigae_puestosbebida/datapackage.json`).
