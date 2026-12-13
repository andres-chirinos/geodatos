---
type: "Dataset"
title: "Mora ATM Centro"
description: "Capa vectorial geosit:mora_atm_centro de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_geosit_mora_atm_centro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_geosit_mora_atm_centro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_mora_atm_centro/metadata.json"
    title: "Metadatos de geosit:mora_atm_centro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_mora_atm_centro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mora ATM Centro"
    alt_label:
      - "geosit:mora_atm_centro"
      - "geodatosbolivia_lapaz_sit_geosit_mora_atm_centro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_geosit_mora_atm_centro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 209284
      sha256: "37b7da4cb1d4c9d056800b5c772ebda7d2ca8b0b6103a4d861f2cece180b5fac"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_geosit_mora_atm_centro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1712905
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_geosit_mora_atm_centro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 98119
      sha256: "25b99c09cb81fe81989bc43dd7591a011ffef624ad1e4215d3d94d3df414742e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_mora_atm_centro/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_mora_atm_centro/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_mora_atm_centro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.14421, -16.51563, -68.115416, -16.483168]
---

# Mora ATM Centro

Capa vectorial geosit:mora_atm_centro de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geosit:mora_atm_centro`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_geosit_mora_atm_centro`](https://archive.org/details/geodatosbolivia_lapaz_sit_geosit_mora_atm_centro)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3853
- **Extensión WGS84:** `[-68.14421, -16.51563, -68.115416, -16.483168]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_mora_atm_centro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_geosit_mora_atm_centro) (`https://archive.org/details/geodatosbolivia_lapaz_sit_geosit_mora_atm_centro`).
[^metadata]: Metadatos de geosit:mora_atm_centro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_mora_atm_centro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/geosit_mora_atm_centro/datapackage.json`).
