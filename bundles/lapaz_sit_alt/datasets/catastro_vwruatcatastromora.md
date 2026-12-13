---
type: "Dataset"
title: "VwRuatCatastroMORA"
description: "Capa vectorial catastro:VwRuatCatastroMORA de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_vwruatcatastromora"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_vwruatcatastromora)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vwruatcatastromora/metadata.json"
    title: "Metadatos de catastro:VwRuatCatastroMORA en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vwruatcatastromora/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "VwRuatCatastroMORA"
    alt_label:
      - "catastro:VwRuatCatastroMORA"
      - "geodatosbolivia_lapaz_sit_alt_catastro_vwruatcatastromora"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_vwruatcatastromora/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4017326
      sha256: "0cb1a378abc4a6377b0f7ac25405afa7e4ca6ecffdfc676349b9b5d6907fe8d1"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_vwruatcatastromora/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 48650117
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_catastro_vwruatcatastromora/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1314562
      sha256: "678cec55fed774c9c63e20ff88168b1b53666cedd82e9e451d7b09bbb5c8adab"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vwruatcatastromora/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vwruatcatastromora/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vwruatcatastromora/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170894, -16.602635, -67.987377, -16.048682]
---

# VwRuatCatastroMORA

Capa vectorial catastro:VwRuatCatastroMORA de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `catastro:VwRuatCatastroMORA`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_catastro_vwruatcatastromora`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_vwruatcatastromora)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 89759
- **Extensión WGS84:** `[-68.170894, -16.602635, -67.987377, -16.048682]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vwruatcatastromora/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_catastro_vwruatcatastromora) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_catastro_vwruatcatastromora`).
[^metadata]: Metadatos de catastro:VwRuatCatastroMORA en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vwruatcatastromora/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/catastro_vwruatcatastromora/datapackage.json`).
