---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Zonas de Inundación"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y la información relevante de las zonas de inundación, en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_inundvlady"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_inundvlady)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_inundvlady/metadata.json"
    title: "Metadatos de geonode:inundvlady en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_inundvlady/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Zonas de Inundación"
    alt_label:
      - "geonode:inundvlady"
      - "geodatosbolivia_mmaya_siarh_2_geonode_inundvlady"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_inundvlady/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12160
      sha256: "ddff0118b8e5d6aee091b22aa6030fa4e52ade2a2fc75d41a6dfe18e9547b572"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_inundvlady/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25624
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_inundvlady/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23957
      sha256: "c6123e555efe0638705644f9e925d6d9f9280275ad636ee1f7ac0c982d4b2aef"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_inundvlady/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_inundvlady/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_inundvlady/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.814698, -18.499685, -66.956588, -17.74656]
---

# Plan Director Cuenca Lago Poopó - Zonas de Inundación

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y la información relevante de las zonas de inundación, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:inundvlady`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_inundvlady`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_inundvlady)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-67.814698, -18.499685, -66.956588, -17.74656]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_inundvlady/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_inundvlady) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_inundvlady`).
[^metadata]: Metadatos de geonode:inundvlady en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_inundvlady/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_inundvlady/datapackage.json`).
