---
type: "Dataset"
title: "UBI Patrimonio Pisos"
description: "Capa vectorial ubi:ubipatrimoniopisos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubipatrimoniopisos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_ubipatrimoniopisos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipatrimoniopisos/metadata.json"
    title: "Metadatos de ubi:ubipatrimoniopisos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipatrimoniopisos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "UBI Patrimonio Pisos"
    alt_label:
      - "ubi:ubipatrimoniopisos"
      - "geodatosbolivia_lapaz_sit_alt_ubi_ubipatrimoniopisos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubipatrimoniopisos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 506573
      sha256: "5ca752dd4a439dc5d5fcd8eff7bf469c851133922b9318486c59a9ff6936f912"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubipatrimoniopisos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2074994
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_ubipatrimoniopisos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 97939
      sha256: "c35b131904b671e19d539352da195b96731345bd5607f37d07a71ff452365f54"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipatrimoniopisos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipatrimoniopisos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipatrimoniopisos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170007, -16.590318, -67.668608, -15.667501]
---

# UBI Patrimonio Pisos

Capa vectorial ubi:ubipatrimoniopisos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ubi:ubipatrimoniopisos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_ubi_ubipatrimoniopisos`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubipatrimoniopisos)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1446
- **Extensión WGS84:** `[-68.170007, -16.590318, -67.668608, -15.667501]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipatrimoniopisos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_ubipatrimoniopisos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_ubipatrimoniopisos`).
[^metadata]: Metadatos de ubi:ubipatrimoniopisos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipatrimoniopisos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_ubipatrimoniopisos/datapackage.json`).
