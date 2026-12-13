---
type: "Dataset"
title: "tblZona"
description: "Capa vectorial lapaz:tblZona_gestion2019 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_tblzona_gestion2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_tblzona_gestion2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblzona_gestion2019/metadata.json"
    title: "Metadatos de lapaz:tblZona_gestion2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblzona_gestion2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "tblZona"
    alt_label:
      - "lapaz:tblZona_gestion2019"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_tblzona_gestion2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_tblzona_gestion2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1473470
      sha256: "eaab57d97ffd6c23583b09c059ca621f9172304344df816be6573e454fb28ac2"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_tblzona_gestion2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31497651
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_tblzona_gestion2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 696655
      sha256: "ac5ed2b22dec971c3e383c5403a02071432d9c7e838f2ac5e71634b93186eb7d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblzona_gestion2019/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblzona_gestion2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblzona_gestion2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.263471, -16.61859, -67.593906, -15.496734]
---

# tblZona

Capa vectorial lapaz:tblZona_gestion2019 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:tblZona_gestion2019`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_tblzona_gestion2019`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_tblzona_gestion2019)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 6651
- **Extensión WGS84:** `[-68.263471, -16.61859, -67.593906, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblzona_gestion2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_tblzona_gestion2019) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_tblzona_gestion2019`).
[^metadata]: Metadatos de lapaz:tblZona_gestion2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblzona_gestion2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblzona_gestion2019/datapackage.json`).
