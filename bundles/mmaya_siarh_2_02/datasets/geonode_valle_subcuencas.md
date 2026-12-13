---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Valle Subcuencas"
description: "Capa vectorial geonode:valle_subcuencas de Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_valle_subcuencas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_valle_subcuencas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_valle_subcuencas/metadata.json"
    title: "Metadatos de geonode:valle_subcuencas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_valle_subcuencas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Valle Subcuencas"
    alt_label:
      - "geonode:valle_subcuencas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_valle_subcuencas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_valle_subcuencas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1620697
      sha256: "0f595b4fd232a3b0255688882356e28bfa6e2eeae926b2c71a75415ff7cecbb0"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_valle_subcuencas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8255971
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_valle_subcuencas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 450769
      sha256: "cd84826db67d671bb7edc981a9c2fb4c5de633ef39050f20c205f4e3f1a77f51"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_valle_subcuencas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_valle_subcuencas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_valle_subcuencas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.53765, -17.87129, -65.573678, -17.231647]
---

# Plan Director Cuenca Río Rocha - Valle Subcuencas

Capa vectorial geonode:valle_subcuencas de Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:valle_subcuencas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_valle_subcuencas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_valle_subcuencas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 450
- **Extensión WGS84:** `[-66.53765, -17.87129, -65.573678, -17.231647]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_valle_subcuencas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_valle_subcuencas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_valle_subcuencas`).
[^metadata]: Metadatos de geonode:valle_subcuencas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_valle_subcuencas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_valle_subcuencas/datapackage.json`).
