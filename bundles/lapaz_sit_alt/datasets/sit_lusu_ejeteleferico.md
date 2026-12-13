---
type: "Dataset"
title: "LUSU Eje Teleferico"
description: "Capa vectorial sit:lusu_ejeteleferico de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_ejeteleferico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_lusu_ejeteleferico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_ejeteleferico/metadata.json"
    title: "Metadatos de sit:lusu_ejeteleferico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_ejeteleferico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LUSU Eje Teleferico"
    alt_label:
      - "sit:lusu_ejeteleferico"
      - "geodatosbolivia_lapaz_sit_alt_sit_lusu_ejeteleferico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_ejeteleferico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5581
      sha256: "e93e3c05febd60e713d325d081fc93e884152b6b51aeec5af566e8ef3d59cd4c"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_ejeteleferico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18865
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_ejeteleferico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21386
      sha256: "54c6251dd7f1d9abcb261862d0d78545d2801bf2fa2679c2f1b90c679e7dfd91"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_ejeteleferico/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_ejeteleferico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_ejeteleferico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.164533, -16.538337, -68.087076, -16.484458]
---

# LUSU Eje Teleferico

Capa vectorial sit:lusu_ejeteleferico de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:lusu_ejeteleferico`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_lusu_ejeteleferico`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_ejeteleferico)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 61
- **Extensión WGS84:** `[-68.164533, -16.538337, -68.087076, -16.484458]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_ejeteleferico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_lusu_ejeteleferico) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_ejeteleferico`).
[^metadata]: Metadatos de sit:lusu_ejeteleferico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_ejeteleferico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_ejeteleferico/datapackage.json`).
