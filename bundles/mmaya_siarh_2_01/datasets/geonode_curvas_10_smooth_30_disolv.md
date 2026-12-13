---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Curvas de Nivel 10m"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la formación de curvas de nivel en la cuenca de rio pampa huari de intervalo cada 10 m."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas_10_smooth_30_disolv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_curvas_10_smooth_30_disolv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_10_smooth_30_disolv/metadata.json"
    title: "Metadatos de geonode:curvas_10_smooth_30_disolv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_10_smooth_30_disolv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Curvas de Nivel 10m"
    alt_label:
      - "geonode:curvas_10_smooth_30_disolv"
      - "geodatosbolivia_mmaya_siarh_2_geonode_curvas_10_smooth_30_disolv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas_10_smooth_30_disolv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 121333785
      sha256: "b7288661646497ca464b7d591f9fd6d9e8bf736da56cb805b0d670aef86dacf8"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas_10_smooth_30_disolv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 245790888
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas_10_smooth_30_disolv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 13578459
      sha256: "bcbfc03fd153be2b376a564b91db3ea1382099f0aaba5406117827c5b9fdb2a6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_10_smooth_30_disolv/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_10_smooth_30_disolv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_10_smooth_30_disolv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.189377, -19.736644, -65.637131, -19.292469]
---

# Plan Director Cuenca Río Pampa Huari – Curvas de Nivel 10m

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la formación de curvas de nivel en la cuenca de rio pampa huari de intervalo cada 10 m.

## Ficha técnica

- **Capa original:** `geonode:curvas_10_smooth_30_disolv`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_curvas_10_smooth_30_disolv`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas_10_smooth_30_disolv)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 184
- **Extensión WGS84:** `[-66.189377, -19.736644, -65.637131, -19.292469]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_10_smooth_30_disolv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_curvas_10_smooth_30_disolv) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas_10_smooth_30_disolv`).
[^metadata]: Metadatos de geonode:curvas_10_smooth_30_disolv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_10_smooth_30_disolv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_10_smooth_30_disolv/datapackage.json`).
