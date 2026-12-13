---
type: "Dataset"
title: "Predios Patrimoniales segun UBI"
description: "Capa vectorial lapaz:patrimoniales_ubi de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_patrimoniales_ubi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_patrimoniales_ubi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_patrimoniales_ubi/metadata.json"
    title: "Metadatos de lapaz:patrimoniales_ubi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_patrimoniales_ubi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Predios Patrimoniales segun UBI"
    alt_label:
      - "lapaz:patrimoniales_ubi"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_patrimoniales_ubi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_patrimoniales_ubi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 80692
      sha256: "00aae03703a6b83a270005a49a778d764d0fc2b37231a386a22e2dd95532913e"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_patrimoniales_ubi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 424438
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_patrimoniales_ubi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 53835
      sha256: "ad252d94a8296a09361535bb1f9afb2903b44aa184215ae4b9e522b3349e2274"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_patrimoniales_ubi/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_patrimoniales_ubi/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_patrimoniales_ubi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.16986, -16.593715, -67.672748, -15.769049]
---

# Predios Patrimoniales segun UBI

Capa vectorial lapaz:patrimoniales_ubi de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:patrimoniales_ubi`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_patrimoniales_ubi`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_patrimoniales_ubi)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1114
- **Extensión WGS84:** `[-68.16986, -16.593715, -67.672748, -15.769049]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_patrimoniales_ubi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_patrimoniales_ubi) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_patrimoniales_ubi`).
[^metadata]: Metadatos de lapaz:patrimoniales_ubi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_patrimoniales_ubi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_patrimoniales_ubi/datapackage.json`).
