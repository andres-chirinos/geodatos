---
type: "Dataset"
title: "Plan Director Cuenca Río Arque y Tapacari - Municipios"
description: "Limite de municipios de la cuenca del Río Arque y Tapacari"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrayt_municipios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrayt_municipios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrayt_municipios/metadata.json"
    title: "Metadatos de geonode:pdcrayt_municipios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrayt_municipios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Arque y Tapacari - Municipios"
    alt_label:
      - "geonode:pdcrayt_municipios"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pdcrayt_municipios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrayt_municipios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 141872
      sha256: "cf1f4061f108681509e9acf5510f96ec8d58bfb2e1371ae4f7ce916df8d7e02e"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrayt_municipios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 434816
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrayt_municipios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 73421
      sha256: "b9923ed02a501e190e32549418b460ca82803585ffea6a2321856d5eba4333c2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrayt_municipios/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrayt_municipios/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrayt_municipios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.205576, -18.616232, -65.618746, -16.829722]
---

# Plan Director Cuenca Río Arque y Tapacari - Municipios

Limite de municipios de la cuenca del Río Arque y Tapacari

## Ficha técnica

- **Capa original:** `geonode:pdcrayt_municipios`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pdcrayt_municipios`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrayt_municipios)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-67.205576, -18.616232, -65.618746, -16.829722]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrayt_municipios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrayt_municipios) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrayt_municipios`).
[^metadata]: Metadatos de geonode:pdcrayt_municipios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrayt_municipios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrayt_municipios/datapackage.json`).
