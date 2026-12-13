---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita – Ganadería"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la ubicación y la información relevante de de la ganadería en el marco del Plan Director de la Cuenca del Río Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ganaderia_comun"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ganaderia_comun)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ganaderia_comun/metadata.json"
    title: "Metadatos de geonode:ganaderia_comun en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ganaderia_comun/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita – Ganadería"
    alt_label:
      - "geonode:ganaderia_comun"
      - "geodatosbolivia_mmaya_siarh_2_geonode_ganaderia_comun"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ganaderia_comun/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 34334
      sha256: "e08ba06e9a1e892f03fd6918a9e028b638eaf7cbff97e73457e95ed6c32822b5"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ganaderia_comun/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 96276
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ganaderia_comun/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29457
      sha256: "28efea88093f2c3bd327ccdf5933735402420565eb18e62bfee75538e06a78eb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ganaderia_comun/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ganaderia_comun/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ganaderia_comun/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.330797, -21.304705, -65.45572, -20.365052]
---

# Plan Director Cuenca Río Cotagaita – Ganadería

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la ubicación y la información relevante de de la ganadería en el marco del Plan Director de la Cuenca del Río Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:ganaderia_comun`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_ganaderia_comun`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ganaderia_comun)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 51
- **Extensión WGS84:** `[-66.330797, -21.304705, -65.45572, -20.365052]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ganaderia_comun/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ganaderia_comun) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ganaderia_comun`).
[^metadata]: Metadatos de geonode:ganaderia_comun en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ganaderia_comun/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ganaderia_comun/datapackage.json`).
