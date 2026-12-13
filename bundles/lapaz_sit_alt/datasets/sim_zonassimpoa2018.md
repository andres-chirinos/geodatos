---
type: "Dataset"
title: "Zonas SIMv2 POA 2018"
description: "Capa vectorial sim:zonasSimPoa2018 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sim_zonassimpoa2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sim_zonassimpoa2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_zonassimpoa2018/metadata.json"
    title: "Metadatos de sim:zonasSimPoa2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_zonassimpoa2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas SIMv2 POA 2018"
    alt_label:
      - "sim:zonasSimPoa2018"
      - "geodatosbolivia_lapaz_sit_alt_sim_zonassimpoa2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sim_zonassimpoa2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 706302
      sha256: "8a2af6fbbec9df01030b584acffba3ec9cfa6f5c8d233fe3db44549a989a0dd4"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sim_zonassimpoa2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2322935
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sim_zonassimpoa2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 212702
      sha256: "9fa1dba4105d2cc4056f78d2bbd32ac4c6ccbabf3c520f6c9986d9db5df3ec2b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_zonassimpoa2018/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_zonassimpoa2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_zonassimpoa2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.250526, -16.6089, -67.623637, -15.663729]
---

# Zonas SIMv2 POA 2018

Capa vectorial sim:zonasSimPoa2018 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sim:zonasSimPoa2018`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sim_zonassimpoa2018`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sim_zonassimpoa2018)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 667
- **Extensión WGS84:** `[-68.250526, -16.6089, -67.623637, -15.663729]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_zonassimpoa2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sim_zonassimpoa2018) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sim_zonassimpoa2018`).
[^metadata]: Metadatos de sim:zonasSimPoa2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_zonassimpoa2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_zonassimpoa2018/datapackage.json`).
