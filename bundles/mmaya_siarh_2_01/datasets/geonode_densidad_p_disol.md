---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Densidad Poblacional"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la densidad poblacional en relación a superficie de la cuenca del rio pampa Huari. Densidad (Hab/km2) 0-12734 12734-45574 45574-98521 98521-170904 >170904"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_densidad_p_disol"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_densidad_p_disol)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidad_p_disol/metadata.json"
    title: "Metadatos de geonode:densidad_p_disol en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidad_p_disol/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Densidad Poblacional"
    alt_label:
      - "geonode:densidad_p_disol"
      - "geodatosbolivia_mmaya_siarh_2_geonode_densidad_p_disol"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_densidad_p_disol/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 76181
      sha256: "2a1a7f26fec77e1f3ee4ee8a60a034b19dcc1b4d4b9f19152a8c4d2ac674f07e"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_densidad_p_disol/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 283907
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_densidad_p_disol/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 80745
      sha256: "8b3790b73cf44f7675abb29509ed28380361fe17adc6eaa1609697c469a7c047"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidad_p_disol/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidad_p_disol/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidad_p_disol/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187806, -19.73484, -65.639033, -19.294303]
---

# Plan Director Cuenca Río Pampa Huari – Densidad Poblacional

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la densidad poblacional en relación a superficie de la cuenca del rio pampa Huari.

Densidad (Hab/km2)
0-12734
12734-45574
45574-98521
98521-170904
>170904

## Ficha técnica

- **Capa original:** `geonode:densidad_p_disol`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_densidad_p_disol`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_densidad_p_disol)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-66.187806, -19.73484, -65.639033, -19.294303]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidad_p_disol/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_densidad_p_disol) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_densidad_p_disol`).
[^metadata]: Metadatos de geonode:densidad_p_disol en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidad_p_disol/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidad_p_disol/datapackage.json`).
