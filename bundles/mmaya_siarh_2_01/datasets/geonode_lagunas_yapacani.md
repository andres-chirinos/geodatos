---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní – Lagunas"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante de las lagunas, en el marco del Plan Director de la Cuenca del Río Yapacaní."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lagunas_yapacani"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_lagunas_yapacani)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagunas_yapacani/metadata.json"
    title: "Metadatos de geonode:lagunas_yapacani en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagunas_yapacani/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní – Lagunas"
    alt_label:
      - "geonode:lagunas_yapacani"
      - "geodatosbolivia_mmaya_siarh_2_geonode_lagunas_yapacani"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lagunas_yapacani/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13735
      sha256: "67e61cbb7467877ef722bf9ac3ea993274d39fa57eba2518a568ea9bfbfbf73d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lagunas_yapacani/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 30361
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lagunas_yapacani/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23913
      sha256: "041a4dab2650e102f9c024eb2b32810c50ad9311d20802a701a5010aa4ef6509"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagunas_yapacani/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagunas_yapacani/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagunas_yapacani/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.465865, -16.922037, -64.075565, -15.986691]
---

# Plan Director Cuenca Río Yapacaní – Lagunas

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante de las lagunas, en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:lagunas_yapacani`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_lagunas_yapacani`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lagunas_yapacani)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-64.465865, -16.922037, -64.075565, -15.986691]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagunas_yapacani/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_lagunas_yapacani) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lagunas_yapacani`).
[^metadata]: Metadatos de geonode:lagunas_yapacani en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagunas_yapacani/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagunas_yapacani/datapackage.json`).
