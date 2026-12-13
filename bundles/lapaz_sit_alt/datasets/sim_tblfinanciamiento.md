---
type: "Dataset"
title: "Gestión Financiamiento"
description: "Capa vectorial sim:tblFinanciamiento de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sim_tblfinanciamiento"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sim_tblfinanciamiento)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_tblfinanciamiento/metadata.json"
    title: "Metadatos de sim:tblFinanciamiento en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_tblfinanciamiento/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Gestión Financiamiento"
    alt_label:
      - "sim:tblFinanciamiento"
      - "geodatosbolivia_lapaz_sit_alt_sim_tblfinanciamiento"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sim_tblfinanciamiento/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 116037
      sha256: "d9d49d977deb54fcd1784b6f392081b2ebdc18b132c0694e04576611d02dfdf3"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sim_tblfinanciamiento/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 786324
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sim_tblfinanciamiento/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31555
      sha256: "bb1c315cac8f48a35d973b76efca6791ef82a3395933a3b9ea0cc4f77eee7c2f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_tblfinanciamiento/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_tblfinanciamiento/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_tblfinanciamiento/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165844, -16.56985, -67.980292, -16.246858]
---

# Gestión Financiamiento

Capa vectorial sim:tblFinanciamiento de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sim:tblFinanciamiento`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sim_tblfinanciamiento`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sim_tblfinanciamiento)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 211
- **Extensión WGS84:** `[-68.165844, -16.56985, -67.980292, -16.246858]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_tblfinanciamiento/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sim_tblfinanciamiento) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sim_tblfinanciamiento`).
[^metadata]: Metadatos de sim:tblFinanciamiento en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_tblfinanciamiento/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_tblfinanciamiento/datapackage.json`).
