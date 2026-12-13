---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Geologia Estructura"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra las estructuras geológicas en la Cuenca del Río Grande: Fallas, anticlinales y sinclinales, en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_geologia_estructura_cuenca_poopo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_geologia_estructura_cuenca_poopo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_estructura_cuenca_poopo/metadata.json"
    title: "Metadatos de geonode:geologia_estructura_cuenca_poopo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_estructura_cuenca_poopo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Geologia Estructura"
    alt_label:
      - "geonode:geologia_estructura_cuenca_poopo"
      - "geodatosbolivia_mmaya_siarh_2_geonode_geologia_estructura_cuenca_poopo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_geologia_estructura_cuenca_poopo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 77587
      sha256: "5f70594781e6f9af29a80c2292d8fc6038eb8bd413bfed1c2e553c7ee6db8b2e"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_geologia_estructura_cuenca_poopo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 225388
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_geologia_estructura_cuenca_poopo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 64434
      sha256: "787782199278962278d21a87e4d59928017f3afc20cb14447ed85d3dc3e6518a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_estructura_cuenca_poopo/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_estructura_cuenca_poopo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_estructura_cuenca_poopo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.992329, -20.005672, -66.357283, -17.144669]
---

# Plan Director Cuenca Lago Poopó - Geologia Estructura

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra las estructuras geológicas en la Cuenca del Río Grande: Fallas, anticlinales y sinclinales, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:geologia_estructura_cuenca_poopo`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_geologia_estructura_cuenca_poopo`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_geologia_estructura_cuenca_poopo)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 295
- **Extensión WGS84:** `[-67.992329, -20.005672, -66.357283, -17.144669]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_estructura_cuenca_poopo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_geologia_estructura_cuenca_poopo) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_geologia_estructura_cuenca_poopo`).
[^metadata]: Metadatos de geonode:geologia_estructura_cuenca_poopo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_estructura_cuenca_poopo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geologia_estructura_cuenca_poopo/datapackage.json`).
