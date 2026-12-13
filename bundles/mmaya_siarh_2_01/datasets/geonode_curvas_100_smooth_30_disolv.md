---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Curvas de Nivel"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la formación de curvas de nivel en la cuenca de Rio Pampa Huari de intervalo cada 100."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas_100_smooth_30_disolv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_curvas_100_smooth_30_disolv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_100_smooth_30_disolv/metadata.json"
    title: "Metadatos de geonode:curvas_100_smooth_30_disolv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_100_smooth_30_disolv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Curvas de Nivel"
    alt_label:
      - "geonode:curvas_100_smooth_30_disolv"
      - "geodatosbolivia_mmaya_siarh_2_geonode_curvas_100_smooth_30_disolv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas_100_smooth_30_disolv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12260862
      sha256: "6b3a97eac75ffc9fe4e8d4df2396ea23970c4a8981f070875c04d424cdcc61d9"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas_100_smooth_30_disolv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24529995
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas_100_smooth_30_disolv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1431619
      sha256: "2f4b52c0f6c1faaa2df0c1a640336c2e7a3f96878165c7358d8eb1bd2ceb8d20"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_100_smooth_30_disolv/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_100_smooth_30_disolv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_100_smooth_30_disolv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.166866, -19.735636, -65.63719, -19.292751]
---

# Plan Director Cuenca Río Pampa Huari – Curvas de Nivel

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la formación de curvas de nivel en la cuenca de Rio Pampa Huari de intervalo cada 100.

## Ficha técnica

- **Capa original:** `geonode:curvas_100_smooth_30_disolv`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_curvas_100_smooth_30_disolv`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas_100_smooth_30_disolv)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-66.166866, -19.735636, -65.63719, -19.292751]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_100_smooth_30_disolv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_curvas_100_smooth_30_disolv) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas_100_smooth_30_disolv`).
[^metadata]: Metadatos de geonode:curvas_100_smooth_30_disolv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_100_smooth_30_disolv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_100_smooth_30_disolv/datapackage.json`).
