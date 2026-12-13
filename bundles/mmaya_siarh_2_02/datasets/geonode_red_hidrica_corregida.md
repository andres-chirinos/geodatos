---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Hidrografia"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari). Muestra la red hídrica de la cuenca del rio Pampa Huari."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_red_hidrica_corregida"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_red_hidrica_corregida)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_hidrica_corregida/metadata.json"
    title: "Metadatos de geonode:red_hidrica_corregida en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_hidrica_corregida/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Hidrografia"
    alt_label:
      - "geonode:red_hidrica_corregida"
      - "geodatosbolivia_mmaya_siarh_2_geonode_red_hidrica_corregida"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_red_hidrica_corregida/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 151002
      sha256: "15fb06cb2b05fdf2f194f2188881a1ba3b87386278f2bb136648d5badc397732"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_red_hidrica_corregida/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 484821
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_red_hidrica_corregida/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 78591
      sha256: "28395e6f71b637b5cc12b580720df4d5c32d10ed1efab08c417724f60a783eb1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_hidrica_corregida/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_hidrica_corregida/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_hidrica_corregida/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.157363, -19.722542, -65.65443, -19.311546]
---

# Plan Director Cuenca Río Pampa Huari – Hidrografia

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari). Muestra la red hídrica de la cuenca del rio Pampa Huari.

## Ficha técnica

- **Capa original:** `geonode:red_hidrica_corregida`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_red_hidrica_corregida`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_red_hidrica_corregida)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 50
- **Extensión WGS84:** `[-66.157363, -19.722542, -65.65443, -19.311546]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_hidrica_corregida/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_red_hidrica_corregida) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_red_hidrica_corregida`).
[^metadata]: Metadatos de geonode:red_hidrica_corregida en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_hidrica_corregida/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_hidrica_corregida/datapackage.json`).
