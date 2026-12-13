---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Agua Potable Mi Agua I, II, III, IV 2017"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la ubicación y la información relevante de proyectos de agua potable del programa Mi Agua I, II, III y IV, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aguapotablemiagua_i_ii_iii_iv_10_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aguapotablemiagua_i_ii_iii_iv_10_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aguapotablemiagua_i_ii_iii_iv_10_2017/metadata.json"
    title: "Metadatos de geonode:aguapotablemiagua_i_ii_iii_iv_10_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aguapotablemiagua_i_ii_iii_iv_10_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Agua Potable Mi Agua I, II, III, IV 2017"
    alt_label:
      - "geonode:aguapotablemiagua_i_ii_iii_iv_10_2017"
      - "geodatosbolivia_mmaya_siarh_2_geonode_aguapotablemiagua_i_ii_iii_iv_10_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aguapotablemiagua_i_ii_iii_iv_10_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 14767
      sha256: "397333d74ab1660c9056f4c9caf2734d761bfdeb56593dd9f619cd1932be78d8"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aguapotablemiagua_i_ii_iii_iv_10_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 80998
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aguapotablemiagua_i_ii_iii_iv_10_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43144
      sha256: "c7e0e6aa2efdc3c82ded4b6f3ac5e61a022baab45d19f4b611b6fc3c609120eb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aguapotablemiagua_i_ii_iii_iv_10_2017/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aguapotablemiagua_i_ii_iii_iv_10_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aguapotablemiagua_i_ii_iii_iv_10_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.172444, -17.043834, -68.084812, -16.012852]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Agua Potable Mi Agua I, II, III, IV 2017

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la ubicación y la información relevante de proyectos de agua potable del programa Mi Agua I, II, III y IV, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:aguapotablemiagua_i_ii_iii_iv_10_2017`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_aguapotablemiagua_i_ii_iii_iv_10_2017`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aguapotablemiagua_i_ii_iii_iv_10_2017)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 167
- **Extensión WGS84:** `[-69.172444, -17.043834, -68.084812, -16.012852]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aguapotablemiagua_i_ii_iii_iv_10_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aguapotablemiagua_i_ii_iii_iv_10_2017) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aguapotablemiagua_i_ii_iii_iv_10_2017`).
[^metadata]: Metadatos de geonode:aguapotablemiagua_i_ii_iii_iv_10_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aguapotablemiagua_i_ii_iii_iv_10_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aguapotablemiagua_i_ii_iii_iv_10_2017/datapackage.json`).
