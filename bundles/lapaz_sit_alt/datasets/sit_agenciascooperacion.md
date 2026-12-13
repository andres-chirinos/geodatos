---
type: "Dataset"
title: "AgenciasCooperacion"
description: "Capa vectorial sit:agenciascooperacion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_agenciascooperacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_agenciascooperacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_agenciascooperacion/metadata.json"
    title: "Metadatos de sit:agenciascooperacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_agenciascooperacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "AgenciasCooperacion"
    alt_label:
      - "sit:agenciascooperacion"
      - "geodatosbolivia_lapaz_sit_alt_sit_agenciascooperacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_agenciascooperacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6110
      sha256: "b6bcd55f1a9c6e12cc1e6048c788d52b6044d3b4c62d55aeaf8b37085972a51a"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_agenciascooperacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12069
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_agenciascooperacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18762
      sha256: "e23617ada9cb1cdc92d134373fdd76dabc94606df60c8de462ba2d01efa04b78"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_agenciascooperacion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_agenciascooperacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_agenciascooperacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.131093, -16.547168, -68.07512, -16.494362]
---

# AgenciasCooperacion

Capa vectorial sit:agenciascooperacion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:agenciascooperacion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_agenciascooperacion`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_agenciascooperacion)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-68.131093, -16.547168, -68.07512, -16.494362]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_agenciascooperacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_agenciascooperacion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_agenciascooperacion`).
[^metadata]: Metadatos de sit:agenciascooperacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_agenciascooperacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_agenciascooperacion/datapackage.json`).
