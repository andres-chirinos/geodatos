---
type: "Dataset"
title: "Areas Radio Taxis"
description: "Tarifario para áreas de radio taxis"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_movilidad_areasradiotaxis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_movilidad_areasradiotaxis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_areasradiotaxis/metadata.json"
    title: "Metadatos de movilidad:areasradiotaxis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_areasradiotaxis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Areas Radio Taxis"
    alt_label:
      - "movilidad:areasradiotaxis"
      - "geodatosbolivia_lapaz_sit_movilidad_areasradiotaxis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_movilidad_areasradiotaxis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 40001
      sha256: "1b553220c0988c7fac95fc33665ea60e8c077e58667a9d32a9e706b475325d97"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_movilidad_areasradiotaxis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 140037
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_movilidad_areasradiotaxis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50855
      sha256: "2b0599889f20b829ff31c88e4c3617da04b98118ed060e9a6cc10447a537b60f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_areasradiotaxis/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_areasradiotaxis/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_areasradiotaxis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170944, -16.577448, -68.019302, -16.436912]
---

# Areas Radio Taxis

Tarifario para áreas de radio taxis

## Ficha técnica

- **Capa original:** `movilidad:areasradiotaxis`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_movilidad_areasradiotaxis`](https://archive.org/details/geodatosbolivia_lapaz_sit_movilidad_areasradiotaxis)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-68.170944, -16.577448, -68.019302, -16.436912]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_areasradiotaxis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_movilidad_areasradiotaxis) (`https://archive.org/details/geodatosbolivia_lapaz_sit_movilidad_areasradiotaxis`).
[^metadata]: Metadatos de movilidad:areasradiotaxis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_areasradiotaxis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/movilidad_areasradiotaxis/datapackage.json`).
