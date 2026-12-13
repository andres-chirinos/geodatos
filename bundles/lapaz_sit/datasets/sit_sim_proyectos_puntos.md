---
type: "Dataset"
title: "Proyectos SIM"
description: "Proyectos SIM por gestion"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_sit_sim_proyectos_puntos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_sim_proyectos_puntos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_sim_proyectos_puntos/metadata.json"
    title: "Metadatos de sit:sim_proyectos_puntos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_sim_proyectos_puntos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos SIM"
    alt_label:
      - "sit:sim_proyectos_puntos"
      - "geodatosbolivia_lapaz_sit_sit_sim_proyectos_puntos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_sim_proyectos_puntos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 166896
      sha256: "1404069120a142e3194910f05ca78450ae4f418ac63d93783772c8e471307be7"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_sim_proyectos_puntos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2268912
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_sit_sim_proyectos_puntos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 81097
      sha256: "199f5b3aa2e749de98494f544cd743ef1e8598c5d6d1b77d8887193afe8f93a1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_sim_proyectos_puntos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_sim_proyectos_puntos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_sim_proyectos_puntos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170665, -16.600679, -67.653452, -15.672251]
---

# Proyectos SIM

Proyectos SIM por gestion

## Ficha técnica

- **Capa original:** `sit:sim_proyectos_puntos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz](../services/lapaz_sit.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_sit_sim_proyectos_puntos`](https://archive.org/details/geodatosbolivia_lapaz_sit_sit_sim_proyectos_puntos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2590
- **Extensión WGS84:** `[-68.170665, -16.600679, -67.653452, -15.672251]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_sim_proyectos_puntos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_sit_sim_proyectos_puntos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_sit_sim_proyectos_puntos`).
[^metadata]: Metadatos de sit:sim_proyectos_puntos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_sim_proyectos_puntos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit/sit_sim_proyectos_puntos/datapackage.json`).
