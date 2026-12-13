---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Capital"
description: "PDCRPH (Plan Director de la Cuenca Río Pampa Huari). Muestra la georreferenciación y ubicación de la capital regional en el área del Plan Director Cuenca Río Pampa Huari."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capital"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_capital)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capital/metadata.json"
    title: "Metadatos de geonode:capital en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capital/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Capital"
    alt_label:
      - "geonode:capital"
      - "geodatosbolivia_mmaya_siarh_2_geonode_capital"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capital/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1910
      sha256: "853a96530676104d87beb5cced3c1a000123dd75abd35f0759b440eff9d61d83"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capital/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 384
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capital/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16685
      sha256: "f885039dfd2eab292c2900bd07771926518f5983df0adf54abaa932c420d7898"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capital/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capital/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capital/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.753507, -19.589273, -65.753507, -19.589273]
---

# Plan Director Cuenca Río Pampa Huari – Capital

PDCRPH (Plan Director de la Cuenca Río Pampa Huari). Muestra la georreferenciación y ubicación de la capital  regional en el área del Plan Director Cuenca Río Pampa Huari.

## Ficha técnica

- **Capa original:** `geonode:capital`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_capital`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capital)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.753507, -19.589273, -65.753507, -19.589273]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capital/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_capital) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capital`).
[^metadata]: Metadatos de geonode:capital en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capital/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capital/datapackage.json`).
