---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Ayllus"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y la información relevante de las comunidades familiares originarias (ayllus), en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ayllus_cuenca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ayllus_cuenca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ayllus_cuenca/metadata.json"
    title: "Metadatos de geonode:ayllus_cuenca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ayllus_cuenca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Ayllus"
    alt_label:
      - "geonode:ayllus_cuenca"
      - "geodatosbolivia_mmaya_siarh_2_geonode_ayllus_cuenca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ayllus_cuenca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 83451
      sha256: "2b8a822cf40e1518c4ff54b150e6f24bbaaa895f53eecbfd4aa5c6bd37aadfff"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ayllus_cuenca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 216151
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ayllus_cuenca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 71424
      sha256: "5779fbd33bf3a87067c0a80cd97972106fe46713f465e3a5d8db2bf42030c6e9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ayllus_cuenca/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ayllus_cuenca/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ayllus_cuenca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.063776, -19.466558, -66.363829, -17.721741]
---

# Plan Director Cuenca Lago Poopó - Ayllus

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y la información relevante de las comunidades familiares originarias (ayllus), en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:ayllus_cuenca`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_ayllus_cuenca`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ayllus_cuenca)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-68.063776, -19.466558, -66.363829, -17.721741]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ayllus_cuenca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ayllus_cuenca) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ayllus_cuenca`).
[^metadata]: Metadatos de geonode:ayllus_cuenca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ayllus_cuenca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ayllus_cuenca/datapackage.json`).
