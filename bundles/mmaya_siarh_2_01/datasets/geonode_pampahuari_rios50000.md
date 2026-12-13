---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari - Ríos 50000"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Muestra los rios escala 1:50.000 y la informacion relevante, en el marco del plan director de la cuenca Rio Pampa Huari."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pampahuari_rios50000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pampahuari_rios50000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pampahuari_rios50000/metadata.json"
    title: "Metadatos de geonode:pampahuari_rios50000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pampahuari_rios50000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari - Ríos 50000"
    alt_label:
      - "geonode:pampahuari_rios50000"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pampahuari_rios50000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pampahuari_rios50000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 297920
      sha256: "719ad9e6de1a47b587c0d1aa5b72618bafb317b904afba577ef6acd3a6ee4a01"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pampahuari_rios50000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 700738
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pampahuari_rios50000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 118049
      sha256: "95a4d69f10ab41740864b5af195ce9cf62c6ece52b01ef55da51ffa1d4238812"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pampahuari_rios50000/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pampahuari_rios50000/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pampahuari_rios50000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.185076, -19.723643, -65.644588, -19.299924]
---

# Plan Director Cuenca Río Pampa Huari - Ríos 50000

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Muestra los rios escala 1:50.000 y la informacion relevante, en el marco del plan director de la cuenca Rio Pampa Huari.

## Ficha técnica

- **Capa original:** `geonode:pampahuari_rios50000`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pampahuari_rios50000`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pampahuari_rios50000)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 600
- **Extensión WGS84:** `[-66.185076, -19.723643, -65.644588, -19.299924]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pampahuari_rios50000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pampahuari_rios50000) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pampahuari_rios50000`).
[^metadata]: Metadatos de geonode:pampahuari_rios50000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pampahuari_rios50000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pampahuari_rios50000/datapackage.json`).
