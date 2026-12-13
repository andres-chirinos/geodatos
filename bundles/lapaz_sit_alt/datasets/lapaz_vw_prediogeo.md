---
type: "Dataset"
title: "vw_PredioGeo"
description: "Capa vectorial lapaz:vw_PredioGeo de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_vw_prediogeo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_vw_prediogeo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_prediogeo/metadata.json"
    title: "Metadatos de lapaz:vw_PredioGeo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_prediogeo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vw_PredioGeo"
    alt_label:
      - "lapaz:vw_PredioGeo"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_vw_prediogeo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_vw_prediogeo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 715301
      sha256: "a32a5ebc150abc4ca1ae500b710dc2905064c92aa01d5a6bc6c3b8d4623718cc"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_vw_prediogeo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3440647
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_vw_prediogeo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 239456
      sha256: "117c629591a85c5d5bef0580055b3c7530c41416ffe817a4bc634b4fe506e040"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_prediogeo/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_prediogeo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_prediogeo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.161422, -16.599272, -68.038802, -16.46781]
---

# vw_PredioGeo

Capa vectorial lapaz:vw_PredioGeo de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:vw_PredioGeo`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_vw_prediogeo`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_vw_prediogeo)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3533
- **Extensión WGS84:** `[-68.161422, -16.599272, -68.038802, -16.46781]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_prediogeo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_vw_prediogeo) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_vw_prediogeo`).
[^metadata]: Metadatos de lapaz:vw_PredioGeo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_prediogeo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_prediogeo/datapackage.json`).
