---
type: "Dataset"
title: "Plan Director Cuenca Rio Grande - Centrales Eléctricas"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación de las centrales eléctricas en el área del Plan Director del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_distribucion_electrica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_distribucion_electrica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_distribucion_electrica/metadata.json"
    title: "Metadatos de geonode:distribucion_electrica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_distribucion_electrica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Grande - Centrales Eléctricas"
    alt_label:
      - "geonode:distribucion_electrica"
      - "geodatosbolivia_mmaya_siarh_2_geonode_distribucion_electrica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_distribucion_electrica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2535
      sha256: "68074cc7425f41e4c7299b9b4a3d739df90c85be0e1a15184cee7daee4a5c9e2"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_distribucion_electrica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3504
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_distribucion_electrica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20033
      sha256: "ef1f7c9bffbc2bffa5f575f5b370a8f25c592042bce71b628b5273c93ad1f13b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_distribucion_electrica/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_distribucion_electrica/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_distribucion_electrica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.581831, -18.408228, -62.89306, -17.339171]
---

# Plan Director Cuenca Rio Grande - Centrales Eléctricas

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación de las centrales eléctricas en el área del Plan Director del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:distribucion_electrica`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_distribucion_electrica`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_distribucion_electrica)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-66.581831, -18.408228, -62.89306, -17.339171]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_distribucion_electrica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_distribucion_electrica) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_distribucion_electrica`).
[^metadata]: Metadatos de geonode:distribucion_electrica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_distribucion_electrica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_distribucion_electrica/datapackage.json`).
