---
type: "Dataset"
title: "Areas Protegidas Municipales 2018"
description: "Capa vectorial sit:ap_municipales2018 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ap_municipales2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ap_municipales2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ap_municipales2018/metadata.json"
    title: "Metadatos de sit:ap_municipales2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ap_municipales2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Areas Protegidas Municipales 2018"
    alt_label:
      - "sit:ap_municipales2018"
      - "geodatosbolivia_lapaz_sit_alt_sit_ap_municipales2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ap_municipales2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 38186
      sha256: "58d5617675f13e43c7909163b731e12ded3edc0723853ace7f5b4168dcb0a215"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ap_municipales2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 99189
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_ap_municipales2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 49717
      sha256: "210a0f61b8bb460c77da620d39446a59645953bf227c90ccd61dae4d1ebf6026"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ap_municipales2018/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ap_municipales2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ap_municipales2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.166675, -16.590298, -68.029695, -16.408772]
---

# Areas Protegidas Municipales 2018

Capa vectorial sit:ap_municipales2018 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:ap_municipales2018`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_ap_municipales2018`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ap_municipales2018)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-68.166675, -16.590298, -68.029695, -16.408772]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ap_municipales2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_ap_municipales2018) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_ap_municipales2018`).
[^metadata]: Metadatos de sit:ap_municipales2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ap_municipales2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_ap_municipales2018/datapackage.json`).
