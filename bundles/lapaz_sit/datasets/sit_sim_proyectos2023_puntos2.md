---
type: "Dataset"
title: "sim_proyectos2023_puntos_2"
description: "Capa vectorial sit:sim_proyectos2023_puntos2 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_sim_proyectos2023_puntos2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_sim_proyectos2023_puntos2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_sim_proyectos2023_puntos2/metadata.json"
    title: "Metadatos de sit:sim_proyectos2023_puntos2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_sim_proyectos2023_puntos2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "sim_proyectos2023_puntos_2"
    alt_label:
      - "sit:sim_proyectos2023_puntos2"
      - "geodatosbolivia_lapaz_sit_sit_sim_proyectos2023_puntos2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_sim_proyectos2023_puntos2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 75689
      sha256: "02cb9db93547a8527dc400edbeb8643d8929fb5490bdffe1938c8c194c2f3e89"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_sim_proyectos2023_puntos2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 792695
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_sim_proyectos2023_puntos2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47174
      sha256: "7d6014382796c68316a2dd35cf19f129c54807b8dce17175b8e9f98c1aca1c5d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_sim_proyectos2023_puntos2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_sim_proyectos2023_puntos2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_sim_proyectos2023_puntos2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169993, -16.600679, -67.666121, -15.672251]
---

# sim_proyectos2023_puntos_2

Capa vectorial sit:sim_proyectos2023_puntos2 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:sim_proyectos2023_puntos2`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_sim_proyectos2023_puntos2`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_sim_proyectos2023_puntos2)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 912
- **Extensión WGS84:** `[-68.169993, -16.600679, -67.666121, -15.672251]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_sim_proyectos2023_puntos2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_sim_proyectos2023_puntos2) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_sim_proyectos2023_puntos2`).
[^metadata]: Metadatos de sit:sim_proyectos2023_puntos2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_sim_proyectos2023_puntos2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_sim_proyectos2023_puntos2/datapackage.json`).
