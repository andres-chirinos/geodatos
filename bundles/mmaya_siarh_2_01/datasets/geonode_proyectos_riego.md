---
type: "Dataset"
title: "Plan Director Cuenca Río Grande - Proyectos Riego"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la ubicación y la información relevante de los proyectos riego, en el marco del Plan Director de la Cuenca del Río Grande."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_riego"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proyectos_riego)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_riego/metadata.json"
    title: "Metadatos de geonode:proyectos_riego en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_riego/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Grande - Proyectos Riego"
    alt_label:
      - "geonode:proyectos_riego"
      - "geodatosbolivia_mmaya_siarh_2_geonode_proyectos_riego"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_riego/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14645
      sha256: "a711f713c0fa1f09cc85fdc5a656d010d987ce20638f0f4eb38373bbebea55da"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_riego/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 63158
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_riego/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35921
      sha256: "4b069c0512b44bd65f3a1e0ad06e47cb8eb8eecc6bc3adfbc106aad4b295f856"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_riego/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_riego/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_riego/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.719792, -19.803544, -62.553959, -16.893088]
---

# Plan Director Cuenca Río Grande - Proyectos Riego

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la ubicación y la información relevante de los proyectos riego, en el marco del Plan Director de la Cuenca del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:proyectos_riego`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_proyectos_riego`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_riego)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 182
- **Extensión WGS84:** `[-66.719792, -19.803544, -62.553959, -16.893088]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_riego/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proyectos_riego) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyectos_riego`).
[^metadata]: Metadatos de geonode:proyectos_riego en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_riego/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectos_riego/datapackage.json`).
